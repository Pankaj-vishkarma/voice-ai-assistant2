"use client"

import { User, Bot } from "lucide-react"
import useVoiceStore from "../../store/voiceStore"

export default function ChatHistory() {

    const { history } = useVoiceStore()

    if (!history.length) {
        return (
            <div className="ai-card text-gray-400 text-sm text-center py-6">
                Start talking to your assistant. Conversation will appear here.
            </div>
        )
    }

    return (

        <div className="ai-card flex flex-col gap-5 max-h-[400px] overflow-y-auto">

            {history.map((msg, i) => (

                <div key={i} className="flex flex-col gap-3">

                    {/* User Message */}

                    <div className="flex items-start gap-2">

                        <User size={18} className="text-blue-400 mt-1" />

                        <div className="bg-slate-800 px-3 py-2 rounded-lg text-sm text-gray-200 max-w-[85%]">
                            {msg.user}
                        </div>

                    </div>


                    {/* AI Message */}

                    <div className="flex items-start gap-2">

                        <Bot size={18} className="text-indigo-400 mt-1" />

                        <div className="bg-slate-900 px-3 py-2 rounded-lg text-sm text-gray-200 max-w-[85%]">
                            {msg.ai}
                        </div>

                    </div>

                </div>

            ))}

        </div>

    )

}