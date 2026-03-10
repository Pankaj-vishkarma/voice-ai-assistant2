"use client"

import { motion } from "framer-motion"

export default function Waveform({ recording }) {

  const bars = new Array(20).fill(0)

  return (

    <div className="wave flex items-end justify-center gap-[4px] h-[40px] w-full max-w-[500px] mx-auto">

      {bars.map((_, i) => (

        <motion.div
          key={i}
          className="wave-bar w-[4px] rounded-full bg-gradient-to-t from-blue-500 via-indigo-500 to-purple-500"
          animate={{
            scaleY: recording
              ? [0.4, 1.3, 0.6, 1.1, 0.5]
              : [0.4, 0.45, 0.4]
          }}
          transition={{
            repeat: Infinity,
            duration: recording ? 0.8 : 2,
            delay: i * 0.05,
            ease: "easeInOut"
          }}
          style={{
            transformOrigin: "bottom"
          }}
        />

      ))}

    </div>

  )

}