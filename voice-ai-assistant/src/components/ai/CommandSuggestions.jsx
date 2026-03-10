"use client"

export default function CommandSuggestions({ onSelect }) {

    const commands = [
        "create task buy milk",
        "show tasks",
        "delete task 1",
        "complete task 1"
    ]

    return (

        <div className="flex flex-wrap gap-2">

            {commands.map((cmd, i) => (

                <button
                    key={i}
                    onClick={() => onSelect(cmd)}
                    className="bg-slate-800 px-3 py-1 rounded-full text-sm hover:bg-slate-700"
                >
                    {cmd}
                </button>

            ))}

        </div>

    )

}