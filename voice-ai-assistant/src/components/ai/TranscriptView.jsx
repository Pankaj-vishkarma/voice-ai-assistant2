"use client"

import useVoiceStore from "../../store/voiceStore"

export default function TranscriptView() {

  const { transcript, processing } = useVoiceStore()

  return (

    <div className="flex flex-col gap-3 w-full">

      {/* Title */}

      <h3 className="text-lg font-semibold text-gray-200">
        Transcript
      </h3>


      {/* Transcript Container */}

      <div className="ai-card min-h-[120px] max-h-[200px] overflow-y-auto flex items-start">

        {processing ? (

          <p className="text-gray-400 animate-pulse">
            Listening and processing your voice...
          </p>

        ) : transcript ? (

          <div className="flex w-full">

            <div className="bg-blue-600 text-white px-4 py-2 rounded-lg max-w-[85%]">
              {transcript}
            </div>

          </div>

        ) : (

          <p className="text-gray-400 italic">
            Speak something like "create task buy milk" and the transcript will appear here.
          </p>

        )}

      </div>

    </div>

  )

}