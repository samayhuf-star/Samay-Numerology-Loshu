# Samay-Numerology-Loshu
import React, { useState } from 'react';
import { Calendar, User, Users, Download, FileText } from 'lucide-react';

const LoShuNumerology = () => {
  const [dob, setDob] = useState('');
  const [name, setName] = useState('');
  const [motherDob, setMotherDob] = useState('');
  const [fatherDob, setFatherDob] = useState('');
  const [report, setReport] = useState(null);
  const [selectedYear, setSelectedYear] = useState(new Date().getFullYear());

  // Lo Shu Grid positions
  const gridPositions = {
    4: { row: 0, col: 0, planet: 'Rahu', element: 'Air', traits: 'Planning, Logic, Systematic' },
    9: { row: 0, col: 1, planet: 'Mars', element: 'Fire', traits: 'Aggression, Energy, Courage' },
    2: { row: 0, col: 2, planet: 'Moon', element: 'Water', traits: 'Emotions, Intuition, Care' },
    3: { row: 1, col: 0, planet: 'Jupiter', element: 'Ether', traits: 'Knowledge, Wisdom, Growth' },
    5: { row: 1, col: 1, planet: 'Mercury', element: 'Earth', traits: 'Communication, Balance, Center' },
    7: { row: 1, col: 2, planet: 'Ketu', element: 'Fire', traits: 'Spirituality, Research, Analysis' },
    8: { row: 2, col: 0, planet: 'Saturn', element: 'Earth', traits: 'Discipline, Hard Work, Delays' },
    1: { row: 2, col: 1, planet: 'Sun', element: 'Fire', traits: 'Leadership, Confidence, Authority' },
    6: { row: 2, col: 2, planet: 'Venus', element: 'Water', traits: 'Luxury, Beauty, Relationships' }
  };

  const calculateNameNumber = (name) => {
    const nameValues = {
      'A': 1, 'I': 1, 'J': 1, 'Q': 1, 'Y': 1,
      'B': 2, 'K': 2, 'R': 2,
      'C': 3, 'G': 3, 'L': 3, 'S': 3,
      'D': 4, 'M': 4, 'T': 4,
      'E': 5, 'H': 5, 'N': 5, 'X': 5,
      'U': 6, 'V': 6, 'W': 6,
      'O': 7, 'Z': 7,
      'F': 8, 'P': 8
    };

    let sum = 0;
    const cleanName = name.toUpperCase().replace(/[^A-Z]/g, '');
    
    for (let char of cleanName) {
      sum += nameValues[char] || 0;
    }

    // Reduce to single digit unless master number
    while (sum > 9 && sum !== 11 && sum !== 22 && sum !== 33) {
      sum = sum.toString().split('').reduce((a, b) => a + parseInt(b), 0);
    }

    return { nameNumber: sum, cleanName, breakdown: cleanName.split('').map(c => ({ char: c, value: nameValues[c] || 0 })) };
  };

  const calculateDriverConductor = (dateStr) => {
    const date = new Date(dateStr);
    const day = date.getDate();
    const month = date.getMonth() + 1;
    const year = date.getFullYear();

    // Driver Number (day of birth reduced to single digit)
    let driver = day;
    while (driver > 9) {
      driver = driver.toString().split('').reduce((a, b) => a + parseInt(b), 0);
    }

    // Conductor Number (full date reduced to single digit)
    let conductor = day + month + year;
    while (conductor > 9) {
      conductor = conductor.toString().split('').reduce((a, b) => a + parseInt(b), 0);
    }

    // Kua Number
    let kuaNumber;
    const yearDigits = year.toString().split('').map(Number);
    const yearSum = yearDigits.reduce((a, b) => a + b, 0);
    const reducedYear = yearSum > 9 ? yearSum.toString().split('').reduce((a, b) => a + parseInt(b), 0) : yearSum;
    
    // Male Kua = 11 - reduced year
    // Female Kua = 4 + reduced year
    // Simplified assuming male, add gender input for accuracy
    kuaNumber = 11 - reducedYear;
    if (kuaNumber <= 0) kuaNumber += 9;

    return { driver, conductor, kuaNumber, day, month, year };
  };

  const buildLoShuGrid = (dateStr) => {
    const fullDate = dateStr.split('-').join('');
    const digits = fullDate.split('').map(Number);
    
    const grid = {
      1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0, 9: 0
    };

    digits.forEach(digit => {
      if (digit >= 1 && digit <= 9) {
        grid[digit]++;
      }
    });

    return grid;
  };

  const analyzePlanes = (grid) => {
    return {
      mental: {
        numbers: [4, 9, 2],
        count: grid[4] + grid[9] + grid[2],
        strength: getPlaneStrength(grid[4] + grid[9] + grid[2]),
        description: 'Thinking, intelligence, memory, analytical abilities'
      },
      emotional: {
        numbers: [3, 5, 7],
        count: grid[3] + grid[5] + grid[7],
        strength: getPlaneStrength(grid[3] + grid[5] + grid[7]),
        description: 'Feelings, sensitivity, intuition, emotional intelligence'
      },
      practical: {
        numbers: [8, 1, 6],
        count: grid[8] + grid[1] + grid[6],
        strength: getPlaneStrength(grid[8] + grid[1] + grid[6]),
        description: 'Action, materialization, physical manifestation'
      },
      thought: {
        numbers: [4, 3, 8],
        count: grid[4] + grid[3] + grid[8],
        strength: getPlaneStrength(grid[4] + grid[3] + grid[8]),
        description: 'Planning, systematic thinking, logical approach'
      },
      will: {
        numbers: [9, 5, 1],
        count: grid[9] + grid[5] + grid[1],
        strength: getPlaneStrength(grid[9] + grid[5] + grid[1]),
        description: 'Determination, willpower, ability to manifest desires'
      },
      action: {
        numbers: [2, 7, 6],
        count: grid[2] + grid[7] + grid[6],
        strength: getPlaneStrength(grid[2] + grid[7] + grid[6]),
        description: 'Implementation, execution, bringing ideas to reality'
      }
    };
  };

  const getPlaneStrength = (count) => {
    if (count === 0) return { level: 'Absent', color: 'red', description: 'Needs conscious development' };
    if (count <= 2) return { level: 'Weak', color: 'orange', description: 'Requires attention and work' };
    if (count <= 4) return { level: 'Moderate', color: 'yellow', description: 'Balanced, can be improved' };
    if (count <= 6) return { level: 'Strong', color: 'lightgreen', description: 'Natural strength in this area' };
    return { level: 'Very Strong', color: 'green', description: 'Exceptional ability, possible dominance' };
  };

  const getNumberMeaning = (num, count) => {
    const meanings = {
      1: {
        planet: 'Sun',
        traits: 'Leadership, confidence, independence, authority',
        absent: 'Lack of self-confidence, dependency on others, low self-esteem',
        single: 'Good leadership qualities, confident but not dominating',
        double: 'Strong leadership, sometimes aggressive, very confident',
        triple: 'Extremely dominating, dictatorial tendencies, ego issues',
        excess: 'Destructive ego, superiority complex, inability to listen'
      },
      2: {
        planet: 'Moon',
        traits: 'Emotions, intuition, nurturing, mental peace',
        absent: 'Emotional instability, lack of intuition, mental restlessness',
        single: 'Balanced emotions, good intuition, caring nature',
        double: 'Very emotional, highly intuitive, over-sensitive at times',
        triple: 'Extreme sensitivity, mood swings, over-emotional reactions',
        excess: 'Mental health issues, depression tendencies, emotional chaos'
      },
      3: {
        planet: 'Jupiter',
        traits: 'Knowledge, wisdom, creativity, optimism',
        absent: 'Lack of confidence, poor communication, negative thinking',
        single: 'Good creative abilities, positive attitude, decent communication',
        double: 'Very creative, excellent communicator, highly knowledgeable',
        triple: 'Genius-level creativity, scattered energy, overconfident',
        excess: 'Unrealistic expectations, impractical ideas, over-ambitious'
      },
      4: {
        planet: 'Rahu',
        traits: 'Logic, planning, systematic approach, stability',
        absent: 'Confusion, lack of planning, disorganized, impractical',
        single: 'Good planning abilities, logical thinking, stable approach',
        double: 'Excellent organizer, very systematic, strong logic',
        triple: 'Over-planning, analysis paralysis, too rigid in approach',
        excess: 'Obsessive planning, inability to adapt, mental rigidity'
      },
      5: {
        planet: 'Mercury',
        traits: 'Communication, balance, business acumen, adaptability',
        absent: 'Communication issues, imbalance, poor business sense',
        single: 'Good communicator, balanced personality, decent business mind',
        double: 'Excellent communication, very balanced, strong business skills',
        triple: 'Restless mind, over-analysis, scattered focus',
        excess: 'Nervous energy, inability to focus, manipulative tendencies'
      },
      6: {
        planet: 'Venus',
        traits: 'Luxury, beauty, relationships, artistic nature',
        absent: 'Lack of luxury, troubled relationships, no appreciation for beauty',
        single: 'Good taste, healthy relationships, appreciation for arts',
        double: 'Strong attraction to luxury, excellent relationships, artistic',
        triple: 'Excessive indulgence, materialistic, relationship obsession',
        excess: 'Addiction to pleasure, financial problems due to luxury spending'
      },
      7: {
        planet: 'Ketu',
        traits: 'Spirituality, research, analysis, mysticism',
        absent: 'Lack of spiritual depth, no research ability, superficial thinking',
        single: 'Good analytical skills, spiritual inclination, research-oriented',
        double: 'Strong spirituality, excellent researcher, deep thinker',
        triple: 'Over-spiritual, detached from reality, isolated',
        excess: 'Escapism, inability to face reality, extreme isolation'
      },
      8: {
        planet: 'Saturn',
        traits: 'Hard work, discipline, delays, karma',
        absent: 'Lack of discipline, avoiding hard work, no patience',
        single: 'Good work ethic, disciplined, patient with results',
        double: 'Very hardworking, highly disciplined, faces obstacles',
        triple: 'Excessive struggles, too much discipline, isolation',
        excess: 'Chronic delays, extreme hardships, depression from struggles'
      },
      9: {
        planet: 'Mars',
        traits: 'Energy, aggression, courage, short temper',
        absent: 'Lack of energy, cowardice, passive nature',
        single: 'Good energy levels, courageous, controlled aggression',
        double: 'High energy, very courageous, aggressive tendencies',
        triple: 'Extreme aggression, anger issues, accidents prone',
        excess: 'Violence tendencies, uncontrolled anger, destructive behavior'
      }
    };

    const meaning = meanings[num];
    if (count === 0) return { ...meaning, current: meaning.absent, level: 'Absent' };
    if (count === 1) return { ...meaning, current: meaning.single, level: 'Single' };
    if (count === 2) return { ...meaning, current: meaning.double, level: 'Double' };
    if (count === 3) return { ...meaning, current: meaning.triple, level: 'Triple' };
    return { ...meaning, current: meaning.excess, level: 'Excess' };
  };

  const checkCompatibility = (dob1, dob2) => {
    const nums1 = calculateDriverConductor(dob1);
    const nums2 = calculateDriverConductor(dob2);

    const grid1 = buildLoShuGrid(dob1);
    const grid2 = buildLoShuGrid(dob2);

    // Driver-Driver compatibility
    const driverCompat = getNumberCompatibility(nums1.driver, nums2.driver);
    
    // Conductor-Conductor compatibility
    const conductorCompat = getNumberCompatibility(nums1.conductor, nums2.conductor);

    // Shared numbers in grids
    const sharedNumbers = [];
    const complementaryNumbers = [];
    
    for (let i = 1; i <= 9; i++) {
      if (grid1[i] > 0 && grid2[i] > 0) {
        sharedNumbers.push(i);
      }
      if (grid1[i] === 0 && grid2[i] > 0) {
        complementaryNumbers.push({ num: i, from: 'person2' });
      }
      if (grid2[i] === 0 && grid1[i] > 0) {
        complementaryNumbers.push({ num: i, from: 'person1' });
      }
    }

    const compatScore = (
      driverCompat.score * 0.3 + 
      conductorCompat.score * 0.3 + 
      (sharedNumbers.length / 9) * 20 +
      (complementaryNumbers.length / 9) * 20
    );

    return {
      driverCompat,
      conductorCompat,
      sharedNumbers,
      complementaryNumbers,
      compatScore: Math.round(compatScore),
      overall: compatScore >= 70 ? 'Excellent' : compatScore >= 50 ? 'Good' : compatScore >= 30 ? 'Moderate' : 'Challenging'
    };
  };

  const getNumberCompatibility = (num1, num2) => {
    const friendlyNumbers = {
      1: [1, 2, 3, 9],
      2: [1, 2, 7, 9],
      3: [1, 3, 5, 6, 9],
      4: [1, 4, 6, 7],
      5: [1, 3, 4, 5, 6, 7],
      6: [3, 4, 5, 6, 8, 9],
      7: [2, 4, 5, 7],
      8: [5, 6, 8],
      9: [1, 2, 3, 6, 9]
    };

    const neutralNumbers = {
      1: [4, 5, 7],
      2: [3, 4, 5, 6],
      3: [2, 4, 7, 8],
      4: [2, 3, 5, 9],
      5: [2, 9],
      6: [1, 2, 7],
      7: [1, 3, 6, 9],
      8: [1, 2, 3, 4, 7, 9],
      9: [4, 5, 7, 8]
    };

    if (num1 === num2) {
      return { relationship: 'Same Number', score: 50, description: 'Similar traits - can be very good or create conflict' };
    }
    
    if (friendlyNumbers[num1]?.includes(num2)) {
      return { relationship: 'Friendly', score: 80, description: 'Naturally compatible, harmonious relationship' };
    }
    
    if (neutralNumbers[num1]?.includes(num2)) {
      return { relationship: 'Neutral', score: 50, description: 'Neither friendly nor hostile, depends on effort' };
    }
    
    return { relationship: 'Challenging', score: 30, description: 'Requires conscious effort and understanding' };
  };

  const checkNameCompatibility = (name, dob) => {
    const nameAnalysis = calculateNameNumber(name);
    const dobNumbers = calculateDriverConductor(dob);

    const driverNameCompat = getNumberCompatibility(dobNumbers.driver, nameAnalysis.nameNumber);
    const conductorNameCompat = getNumberCompatibility(dobNumbers.conductor, nameAnalysis.nameNumber);

    const overallScore = (driverNameCompat.score + conductorNameCompat.score) / 2;

    return {
      nameNumber: nameAnalysis.nameNumber,
      driver: dobNumbers.driver,
      conductor: dobNumbers.conductor,
      driverNameCompat,
      conductorNameCompat,
      overallScore: Math.round(overallScore),
      recommendation: overallScore >= 65 ? 'Excellent match! Name supports your life path.' : 
                      overallScore >= 50 ? 'Good match. Name is compatible with your numbers.' :
                      overallScore >= 35 ? 'Moderate. Consider name adjustments for better alignment.' :
                      'Poor match. Strongly consider changing name spelling.',
      breakdown: nameAnalysis.breakdown
    };
  };

  const generateReport = () => {
    if (!dob) {
      alert('Please enter your date of birth');
      return;
    }

    const grid = buildLoShuGrid(dob);
    const numbers = calculateDriverConductor(dob);
    const planes = analyzePlanes(grid);
    
    const numberMeanings = {};
    for (let i = 1; i <= 9; i++) {
      numberMeanings[i] = getNumberMeaning(i, grid[i]);
    }

    let nameCompat = null;
    if (name) {
      nameCompat = checkNameCompatibility(name, dob);
    }

    let motherCompat = null;
    if (motherDob) {
      motherCompat = checkCompatibility(dob, motherDob);
    }

    let fatherCompat = null;
    if (fatherDob) {
      fatherCompat = checkCompatibility(dob, fatherDob);
    }

    setReport({
      grid,
      numbers,
      planes,
      numberMeanings,
      nameCompat,
      motherCompat,
      fatherCompat,
      dob,
      name
    });
  };

  const renderGrid = (grid) => {
    const gridArray = [
      [4, 9, 2],
      [3, 5, 7],
      [8, 1, 6]
    ];

    return (
      <div className="inline-block border-4 border-gray-800 rounded-lg overflow-hidden">
        {gridArray.map((row, rowIdx) => (
          <div key={rowIdx} className="flex">
            {row.map((num, colIdx) => (
              <div
                key={colIdx}
                className="w-24 h-24 border-2 border-gray-600 flex flex-col items-center justify-center bg-gradient-to-br from-blue-50 to-indigo-50"
              >
                <div className="text-3xl font-bold text-indigo-900">{num}</div>
                <div className="text-xs text-gray-600 mt-1">
                  {grid[num] > 0 ? '●'.repeat(grid[num]) : '○'}
                </div>
                <div className="text-xs font-semibold text-indigo-600 mt-1">
                  {gridPositions[num].planet}
                </div>
              </div>
            ))}
          </div>
        ))}
      </div>
    );
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 via-purple-50 to-pink-50 p-8">
      <div className="max-w-6xl mx-auto">
        <div className="bg-white rounded-2xl shadow-2xl p-8 mb-8">
          <h1 className="text-4xl font-bold text-center mb-2 bg-gradient-to-r from-indigo-600 to-purple-600 bg-clip-text text-transparent">
            Lo Shu Grid Numerology Report
          </h1>
          <p className="text-center text-gray-600 mb-8">Ancient Chinese Numerology System - Complete Life Analysis</p>

          <div className="grid md:grid-cols-2 gap-6 mb-6">
            <div>
              <label className="flex items-center gap-2 text-sm font-semibold text-gray-700 mb-2">
                <Calendar size={16} /> Your Date of Birth *
              </label>
              <input
                type="date"
                value={dob}
                onChange={(e) => setDob(e.target.value)}
                className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:outline-none"
              />
            </div>

            <div>
              <label className="flex items-center gap-2 text-sm font-semibold text-gray-700 mb-2">
                <User size={16} /> Your Full Name (Optional)
              </label>
              <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Enter your full name"
                className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:outline-none"
              />
            </div>

            <div>
              <label className="flex items-center gap-2 text-sm font-semibold text-gray-700 mb-2">
                <Users size={16} /> Mother's Date of Birth (Optional)
              </label>
              <input
                type="date"
                value={motherDob}
                onChange={(e) => setMotherDob(e.target.value)}
                className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:outline-none"
              />
            </div>

            <div>
              <label className="flex items-center gap-2 text-sm font-semibold text-gray-700 mb-2">
                <Users size={16} /> Father's Date of Birth (Optional)
              </label>
              <input
                type="date"
                value={fatherDob}
                onChange={(e) => setFatherDob(e.target.value)}
                className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:outline-none"
              />
            </div>
          </div>

          <button
            onClick={generateReport}
            className="w-full bg-gradient-to-r from-indigo-600 to-purple-600 text-white py-4 rounded-lg font-semibold text-lg hover:from-indigo-700 hover:to-purple-700 transition-all flex items-center justify-center gap-2"
          >
            <FileText size={20} /> Generate Complete Report
          </button>
        </div>

        {report && (
          <div className="space-y-8">
            {/* Basic Numbers */}
            <div className="bg-white rounded-2xl shadow-xl p-8">
              <h2 className="text-2xl font-bold mb-6 text-indigo-900">📊 Your Core Numbers</h2>
              <div className="grid md:grid-cols-3 gap-6">
                <div className="bg-gradient-to-br from-blue-50 to-blue-100 p-6 rounded-xl">
                  <h3 className="font-semibold text-gray-700 mb-2">Driver Number (Mulank)</h3>
                  <div className="text-5xl font-bold text-blue-600 mb-2">{report.numbers.driver}</div>
                  <p className="text-sm text-gray-600">Day: {report.numbers.day}</p>
                  <p className="text-xs text-gray-500 mt-2">Your personality & how others see you</p>
                </div>
                <div className="bg-gradient-to-br from-purple-50 to-purple-100 p-6 rounded-xl">
                  <h3 className="font-semibold text-gray-700 mb-2">Conductor Number (Bhagyank)</h3>
                  <div className="text-5xl font-bold text-purple-600 mb-2">{report.numbers.conductor}</div>
                  <p className="text-sm text-gray-600">Full DOB Sum</p>
                  <p className="text-xs text-gray-500 mt-2">Your destiny & life path</p>
                </div>
                <div className="bg-gradient-to-br from-pink-50 to-pink-100 p-6 rounded-xl">
                  <h3 className="font-semibold text-gray-700 mb-2">Kua Number</h3>
                  <div className="text-5xl font-bold text-pink-600 mb-2">{report.numbers.kuaNumber}</div>
                  <p className="text-sm text-gray-600">Feng Shui Direction</p>
                  <p className="text-xs text-gray-500 mt-2">Lucky directions & energies</p>
                </div>
              </div>
            </div>

            {/* Lo Shu Grid */}
            <div className="bg-white rounded-2xl shadow-xl p-8">
              <h2 className="text-2xl font-bold mb-6 text-indigo-900">🔢 Your Lo Shu Grid</h2>
              <div className="flex flex-col items-center">
                {renderGrid(report.grid)}
                <p className="text-sm text-gray-600 mt-4 text-center max-w-2xl">
                  The Lo Shu Grid is created from your date of birth. Each number represents a planet and specific life areas.
                  Dots (●) show presence, circles (○) show absence.
                </p>
              </div>
            </div>

            {/* Planes Analysis */}
            <div className="bg-white rounded-2xl shadow-xl p-8">
              <h2 className="text-2xl font-bold mb-6 text-indigo-900">🎯 Planes of Expression</h2>
              <div className="space-y-4">
                {Object.entries(report.planes).map(([key, plane]) => (
                  <div key={key} className="border-2 rounded-xl p-4" style={{ borderColor: plane.strength.color }}>
                    <div className="flex items-center justify-between mb-2">
                      <h3 className="font-bold text-lg capitalize">{key} Plane</h3>
                      <span 
                        className="px-4 py-1 rounded-full text-white font-semibold"
                        style={{ backgroundColor: plane.strength.color }}
                      >
                        {plane.strength.level}
                      </span>
                    </div>
                    <p className="text-sm text-gray-600 mb-2">Numbers: {plane.numbers.join(', ')} | Count: {plane.count}</p>
                    <p className="text-sm text-gray-700 mb-2">{plane.description}</p>
                    <p className="text-sm text-gray-600 italic">{plane.strength.description}</p>
                  </div>
                ))}
              </div>
            </div>

            {/* Detailed Number Analysis */}
            <div className="bg-white rounded-2xl shadow-xl p-8">
              <h2 className="text-2xl font-bold mb-6 text-indigo-900">🌟 Detailed Number Analysis</h2>
              <div className="grid md:grid-cols-3 gap-4">
                {[1, 2, 3, 4, 5, 6, 7, 8, 9].map(num => {
                  const analysis = report.numberMeanings[num];
                  const count = report.grid[num];
                  return (
                    <div 
                      key={num} 
                      className={`border-2 rounded-xl p-4 ${count === 0 ? 'bg-red-50 border-red-300' : count <= 2 ? 'bg-green-50 border-green-300' : 'bg-yellow-50 border-yellow-300'}`}
                    >
                      <div className="flex items-center justify-between mb-3">
                        <div className="text-3xl font-bold text-indigo-900">{num}</div>
                        <div className="text-sm font-semibold bg-white px-3 py-1 rounded-full">
                          {count === 0 ? 'Absent' : `${count}x`}
                        </div>
                      </div>
                      <div className="text-xs font-semibold text-purple-600 mb-2">{analysis.planet}</div>
                      <div className="text-sm font-semibold text-gray-700 mb-2">{analysis.traits}</div>
                      <div className="text-sm text-gray-600 italic">{analysis.current}</div>
                    </div>
                  );
                })}
              </div>
            </div>

            {/* Name Compatibility */}
            {report.nameCompat && (
              <div className="bg-white rounded-2xl shadow-xl p-8">
                <h2 className="text-2xl font-bold mb-6 text-indigo-900">✍️ Name Compatibility Analysis</h2>
                <div className="space-y-4">
                  <div className="bg-gradient-to-r from-indigo-50 to-purple-50 p-6 rounded-xl">
                    <div className="flex justify-between items-center mb-4">
                      <h3 className="font-bold text-xl">Overall Compatibility</h3>
                      <div className="text-4xl font-bold text-indigo-600">{report.nameCompat.overallScore}%</div>
                    </div>
                    <p className="text-lg font-semibold text-gray-700 mb-2">{report.nameCompat.recommendation}</p>
                  </div>

                  <div className="grid md:grid-cols-2 gap-4">
                    <div className="border-2 border-indigo-200 rounded-xl p-4">
                      <h4 className="font-semibold mb-2">Name Number: {report.nameCompat.nameNumber}</h4>
                      <div className="text-sm space-y-1">
                        {report.nameCompat.breakdown.map((item, idx) => (
                          <div key={idx} className="flex justify-between">
                            <span>{item.char}</span>
                            <span className="text-gray-600">{item.value}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                    <div className="space-y-3">
                      <div className="border-2 border-blue-200 rounded-xl p-4">
                        <h4 className="font-semibold mb-2">With Driver Number ({report.nameCompat.driver})</h4>
                        <p className="text-sm text-gray-600">{report.nameCompat.driverNameCompat.description}</p>
                        <div className="text-2xl font-bold text-blue-600 mt-2">{report.nameCompat.driverNameCompat.score}%</div>
                      </div>
                      <div className="border-2 border-purple-200 rounded-xl p-4">
                        <h4 className="font-semibold mb-2">With Conductor Number ({report.nameCompat.conductor})</h4>
                        <p className="text-sm text-gray-600">{report.nameCompat.conductorNameCompat.description}</p>
                        <div className="text-2xl font-bold text-purple-600 mt-2">{report.nameCompat.conductorNameCompat.score}%</div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Mother Compatibility */}
            {report.motherCompat && (
              <div className="bg-white rounded-2xl shadow-xl p-8">
                <h2 className="text-2xl font-bold mb-6 text-indigo-900">👩 Compatibility with Mother</h2>
                <div className="space-y-4">
                  <div className="bg-gradient-to-r from-pink-50 to-rose-50 p-6 rounded-xl">
                    <div className="flex justify-between items-center mb-4">
                      <h3 className="font-bold text-xl">Overall Relationship Score</h3>
                      <div className="text-4xl font-bold text-pink-600">{report.motherCompat.compatScore}%</div>
                    </div>
                    <p className="text-lg font-semibold text-gray-700">{report.motherCompat.overall} Compatibility</p>
                  </div>

                  <div className="grid md:grid-cols-2 gap-4">
                    <div className="border-2 border-pink-200 rounded-xl p-4">
                      <h4 className="font-semibold mb-2">Driver Number Compatibility</h4>
                      <p className="text-sm text-gray-600 mb-2">{report.motherCompat.driverCompat.description}</p>
                      <div className="text-2xl font-bold text-pink-600">{report.motherCompat.driverCompat.score}%</div>
                    </div>
                    <div className="border-2 border-rose-200 rounded-xl p-4">
                      <h4 className="font-semibold mb-2">Conductor Number Compatibility</h4>
                      <p className="text-sm text-gray-600 mb-2">{report.motherCompat.conductorCompat.description}</p>
                      <div className="text-2xl font-bold text-rose-600">{report.motherCompat.conductorCompat.score}%</div>
                    </div>
                  </div>

                  <div className="border-2 border-pink-200 rounded-xl p-4">
                    <h4 className="font-semibold mb-3">Shared Life Areas (Numbers)</h4>
                    <div className="flex flex-wrap gap-2">
                      {report.motherCompat.sharedNumbers.length > 0 ? (
                        report.motherCompat.sharedNumbers.map(num => (
                          <span key={num} className="bg-pink-100 px-3 py-1 rounded-full text-sm font-semibold">
                            {num} - {gridPositions[num].planet}
                          </span>
                        ))
                      ) : (
                        <p className="text-sm text-gray-500">No shared numbers - complementary strengths</p>
                      )}
                    </div>
                  </div>

                  <div className="border-2 border-rose-200 rounded-xl p-4">
                    <h4 className="font-semibold mb-3">Complementary Strengths</h4>
                    <p className="text-sm text-gray-600 mb-2">
                      Areas where you complement each other (one has, other doesn't):
                    </p>
                    <div className="space-y-1 text-sm">
                      {report.motherCompat.complementaryNumbers.length > 0 ? (
                        report.motherCompat.complementaryNumbers.map((item, idx) => (
                          <div key={idx}>
                            • Number {item.num} ({gridPositions[item.num].planet}) - {item.from === 'person1' ? 'You bring this strength' : 'Mother brings this strength'}
                          </div>
                        ))
                      ) : (
                        <p className="text-gray-500">Both have similar number patterns</p>
                      )}
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Father Compatibility */}
            {report.fatherCompat && (
              <div className="bg-white rounded-2xl shadow-xl p-8">
                <h2 className="text-2xl font-bold mb-6 text-indigo-900">👨 Compatibility with Father</h2>
                <div className="space-y-4">
                  <div className="bg-gradient-to-r from-blue-50 to-cyan-50 p-6 rounded-xl">
                    <div className="flex justify-between items-center mb-4">
                      <h3 className="font-bold text-xl">Overall Relationship Score</h3>
                      <div className="text-4xl font-bold text-blue-600">{report.fatherCompat.compatScore}%</div>
                    </div>
                    <p className="text-lg font-semibold text-gray-700">{report.fatherCompat.overall} Compatibility</p>
                  </div>

                  <div className="grid md:grid-cols-2 gap-4">
                    <div className="border-2 border-blue-200 rounded-xl p-4">
                      <h4 className="font-semibold mb-2">Driver Number Compatibility</h4>
                      <p className="text-sm text-gray-600 mb-2">{report.fatherCompat.driverCompat.description}</p>
                      <div className="text-2xl font-bold text-blue-600">{report.fatherCompat.driverCompat.score}%</div>
                    </div>
                    <div className="border-2 border-cyan-200 rounded-xl p-4">
                      <h4 className="font-semibold mb-2">Conductor Number Compatibility</h4>
                      <p className="text-sm text-gray-600 mb-2">{report.fatherCompat.conductorCompat.description}</p>
                      <div className="text-2xl font-bold text-cyan-600">{report.fatherCompat.conductorCompat.score}%</div>
                    </div>
                  </div>

                  <div className="border-2 border-blue-200 rounded-xl p-4">
                    <h4 className="font-semibold mb-3">Shared Life Areas (Numbers)</h4>
                    <div className="flex flex-wrap gap-2">
                      {report.fatherCompat.sharedNumbers.length > 0 ? (
                        report.fatherCompat.sharedNumbers.map(num => (
                          <span key={num} className="bg-blue-100 px-3 py-1 rounded-full text-sm font-semibold">
                            {num} - {gridPositions[num].planet}
                          </span>
                        ))
                      ) : (
                        <p className="text-sm text-gray-500">No shared numbers - complementary strengths</p>
                      )}
                    </div>
                  </div>

                  <div className="border-2 border-cyan-200 rounded-xl p-4">
                    <h4 className="font-semibold mb-3">Complementary Strengths</h4>
                    <p className="text-sm text-gray-600 mb-2">
                      Areas where you complement each other (one has, other doesn't):
                    </p>
                    <div className="space-y-1 text-sm">
                      {report.fatherCompat.complementaryNumbers.length > 0 ? (
                        report.fatherCompat.complementaryNumbers.map((item, idx) => (
                          <div key={idx}>
                            • Number {item.num} ({gridPositions[item.num].planet}) - {item.from === 'person1' ? 'You bring this strength' : 'Father brings this strength'}
                          </div>
                        ))
                      ) : (
                        <p className="text-gray-500">Both have similar number patterns</p>
                      )}
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Remedies Section */}
            <div className="bg-white rounded-2xl shadow-xl p-8">
              <h2 className="text-2xl font-bold mb-6 text-indigo-900">💡 Remedies & Recommendations</h2>
              <div className="space-y-4">
                {Object.entries(report.grid).filter(([num, count]) => count === 0).map(([num]) => (
                  <div key={num} className="border-2 border-orange-200 rounded-xl p-4 bg-orange-50">
                    <h3 className="font-bold text-lg mb-2">Missing Number {num} - {gridPositions[parseInt(num)].planet}</h3>
                    <div className="text-sm text-gray-700 space-y-2">
                      <p><strong>Recommendation:</strong> Wear colors associated with {gridPositions[parseInt(num)].planet}</p>
                      <p><strong>Practice:</strong> {report.numberMeanings[parseInt(num)].traits}</p>
                      <p><strong>Develop:</strong> Conscious effort needed in this life area</p>
                    </div>
                  </div>
                ))}
                {Object.entries(report.grid).filter(([num, count]) => count > 3).map(([num, count]) => (
                  <div key={num} className="border-2 border-yellow-200 rounded-xl p-4 bg-yellow-50">
                    <h3 className="font-bold text-lg mb-2">Excess Number {num} ({count}x) - {gridPositions[parseInt(num)].planet}</h3>
                    <div className="text-sm text-gray-700 space-y-2">
                      <p><strong>Warning:</strong> {report.numberMeanings[parseInt(num)].current}</p>
                      <p><strong>Balance needed:</strong> Avoid over-expression of these traits</p>
                      <p><strong>Practice moderation</strong> in areas governed by this number</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        <div className="bg-white rounded-2xl shadow-xl p-6 mt-8">
          <h3 className="font-bold text-lg mb-3">📚 About Lo Shu Grid Numerology</h3>
          <div className="text-sm text-gray-600 space-y-2">
            <p>The Lo Shu Grid is an ancient Chinese numerology system based on a 3x3 magic square where each row, column, and diagonal adds up to 15.</p>
            <p><strong>Core Concepts:</strong></p>
            <ul className="list-disc list-inside space-y-1 ml-4">
              <li><strong>Driver Number (Mulank):</strong> Your day of birth reduced to single digit - represents personality</li>
              <li><strong>Conductor Number (Bhagyank):</strong> Sum of full DOB - represents destiny and life path</li>
              <li><strong>Kua Number:</strong> Feng Shui direction number for favorable energies</li>
              <li><strong>Planes:</strong> Mental, Emotional, Practical (horizontal), Thought, Will, Action (vertical)</li>
              <li><strong>Missing Numbers:</strong> Areas requiring conscious development</li>
              <li><strong>Repeated Numbers:</strong> Natural strengths, but excess can cause imbalance</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default LoShuNumerology;
