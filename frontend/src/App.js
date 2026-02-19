import React from 'react';
import Header from './components/Header';
import Hero from './components/Hero';
import ImpactMetrics from './components/ImpactMetrics';
import Experience from './components/Experience';
import Skills from './components/Skills';
import EducationCertifications from './components/EducationCertifications';
import Contact from './components/Contact';
import Footer from './components/Footer';
import './App.css';

function App() {
  return (
    <div className="App bg-[#0a0a0f]">
      <Header />
      <main>
        <Hero />
        <ImpactMetrics />
        <Experience />
        <Skills />
        <EducationCertifications />
        <Contact />
      </main>
      <Footer />
    </div>
  );
}

export default App;