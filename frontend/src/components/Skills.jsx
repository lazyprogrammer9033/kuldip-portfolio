import React, { useRef } from 'react';
import { motion, useInView } from 'framer-motion';
import { skills } from '../data/mockData';

const Skills = () => {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, amount: 0.3 });

  const getCategoryColor = (category) => {
    const colors = {
      cloud: 'from-cyan-400 to-blue-500',
      programming: 'from-blue-400 to-indigo-500',
      itsm: 'from-cyan-500 to-teal-500',
      automation: 'from-blue-500 to-cyan-400',
      ai: 'from-indigo-400 to-blue-500',
      soft: 'from-cyan-400 to-blue-400',
      devops: 'from-blue-500 to-indigo-600',
      infrastructure: 'from-cyan-500 to-blue-600',
      operations: 'from-blue-400 to-cyan-500'
    };
    return colors[category] || 'from-cyan-400 to-blue-500';
  };

  return (
    <section id="skills" className="py-20 bg-[#0a0a0f] relative overflow-hidden">
      {/* Background Effects */}
      <div className="absolute inset-0">
        <div className="absolute top-1/3 left-0 w-96 h-96 bg-cyan-500/10 rounded-full blur-3xl"></div>
        <div className="absolute bottom-1/3 right-0 w-96 h-96 bg-blue-500/10 rounded-full blur-3xl"></div>
      </div>

      <div className="container mx-auto px-6 relative z-10" ref={ref}>
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={isInView ? { opacity: 1, y: 0 } : { opacity: 0, y: 30 }}
          transition={{ duration: 0.6 }}
          className="text-center mb-16"
        >
          <h2 className="text-4xl lg:text-5xl font-bold text-white mb-4">
            Skills & <span className="bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">Expertise</span>
          </h2>
          <p className="text-gray-400 text-lg max-w-2xl mx-auto">
            A comprehensive toolkit spanning cloud infrastructure, automation, AI, and leadership
          </p>
        </motion.div>

        {/* Skills Cloud */}
        <div className="max-w-6xl mx-auto">
          <div className="flex flex-wrap justify-center gap-4">
            {skills.map((skill, index) => (
              <motion.div
                key={skill.id}
                initial={{ opacity: 0, scale: 0.8, y: 20 }}
                animate={isInView ? { opacity: 1, scale: 1, y: 0 } : { opacity: 0, scale: 0.8, y: 20 }}
                transition={{
                  duration: 0.5,
                  delay: index * 0.05,
                  type: 'spring',
                  stiffness: 100
                }}
                whileHover={{
                  scale: 1.1,
                  y: -5,
                  transition: { duration: 0.2 }
                }}
                className="group relative"
              >
                <div className="relative px-6 py-4 rounded-xl bg-gradient-to-br from-white/5 to-white/[0.02] border border-white/10 backdrop-blur-lg hover:border-cyan-500/50 transition-all duration-300 cursor-pointer overflow-hidden">
                  {/* Animated background gradient */}
                  <div className={`absolute inset-0 bg-gradient-to-r ${getCategoryColor(skill.category)} opacity-0 group-hover:opacity-10 transition-opacity duration-300`}></div>
                  
                  {/* Skill name */}
                  <div className="relative z-10">
                    <span className="text-base font-semibold text-white group-hover:text-cyan-400 transition-colors duration-300">
                      {skill.name}
                    </span>
                  </div>

                  {/* Proficiency indicator (hidden, shows on hover) */}
                  <div className="absolute bottom-0 left-0 right-0 h-0.5 bg-gradient-to-r from-transparent via-cyan-500 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
                </div>

                {/* Floating proficiency level on hover */}
                <motion.div
                  initial={{ opacity: 0, y: 10 }}
                  whileHover={{ opacity: 1, y: 0 }}
                  className="absolute -bottom-8 left-1/2 transform -translate-x-1/2 opacity-0 group-hover:opacity-100 transition-opacity duration-300 pointer-events-none"
                >
                  <div className="px-3 py-1 rounded-full bg-gradient-to-r from-cyan-500 to-blue-600 text-white text-xs font-semibold whitespace-nowrap">
                    {skill.level}% Proficiency
                  </div>
                </motion.div>
              </motion.div>
            ))}
          </div>
        </div>

        {/* Skills Legend */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={isInView ? { opacity: 1, y: 0 } : { opacity: 0, y: 20 }}
          transition={{ duration: 0.6, delay: 0.8 }}
          className="mt-16 text-center"
        >
          <p className="text-sm text-gray-500 italic">
            Hover over skills to see proficiency levels
          </p>
        </motion.div>
      </div>
    </section>
  );
};

export default Skills;