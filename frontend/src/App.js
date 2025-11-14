import React, { useState } from 'react';
import './App.css';
import FormInput from './components/FormInput';
import AnalysisReport from './components/AnalysisReport';

function App() {
  const [analysisResult, setAnalysisResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleFormSubmit = async (formData) => {
    setLoading(true);
    setAnalysisResult(null);
    
    try {
      const response = await fetch('http://localhost:8000/api/submit-form', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          form_name: 'Form Submission',
          form_data: formData
        })
      });

      if (!response.ok) {
        throw new Error('Failed to submit form');
      }

      const result = await response.json();
      
      // Fetch the full analysis report
      const analysisResponse = await fetch(
        `http://localhost:8000/api/analysis/${result.submission_id}`
      );
      const analysis = await analysisResponse.json();
      
      setAnalysisResult(analysis);
    } catch (error) {
      console.error('Error:', error);
      if (error.message.includes('Failed to fetch') || error.message.includes('ERR_CONNECTION_REFUSED')) {
        alert('❌ Backend server is not running!\n\nPlease start the backend:\n1. Open a new terminal\n2. cd backend\n3. python main.py\n\nThen try again.');
      } else {
        alert(`Error processing form: ${error.message}\n\nPlease check:\n1. Backend is running on http://localhost:8000\n2. Check browser console for details`);
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <div className="header-box">
          <h1>
            <span>🔍</span>
            <span>Smart Form Analyzer</span>
          </h1>
          <p>AI-powered form analysis with NLP and RAG</p>
        </div>
      </header>

      <main className="App-main">
        <div className="container">
          <FormInput onSubmit={handleFormSubmit} loading={loading} />
          
          {analysisResult && (
            <AnalysisReport result={analysisResult} />
          )}
        </div>
      </main>
    </div>
  );
}

export default App;

