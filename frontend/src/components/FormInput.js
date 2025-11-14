import React, { useState } from 'react';

function FormInput({ onSubmit, loading }) {
  const [formFields, setFormFields] = useState([
    { id: 1, question: '', answer: '' }
  ]);

  const addField = () => {
    setFormFields([...formFields, { 
      id: formFields.length + 1, 
      question: '', 
      answer: '' 
    }]);
  };

  const removeField = (id) => {
    if (formFields.length > 1) {
      setFormFields(formFields.filter(field => field.id !== id));
    }
  };

  const updateField = (id, field, value) => {
    setFormFields(formFields.map(f => 
      f.id === id ? { ...f, [field]: value } : f
    ));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    
    // Convert form fields to form_data object
    const formData = {};
    formFields.forEach(field => {
      if (field.question && field.answer) {
        formData[field.question] = field.answer;
      }
    });

    if (Object.keys(formData).length === 0) {
      alert('Please fill in at least one question and answer');
      return;
    }

    onSubmit(formData);
  };

  return (
    <div className="card">
      <h2 className="card-title">
        <span>📝</span>
        <span>Form Input</span>
      </h2>
      <form onSubmit={handleSubmit}>
        {formFields.map((field, index) => (
          <div key={field.id} className="form-group">
            <div style={{ display: 'flex', gap: '10px', alignItems: 'flex-start' }}>
              <div style={{ flex: 1 }}>
                <label>Question {index + 1}</label>
                <input
                  type="text"
                  placeholder="e.g., Do you use encryption for data storage?"
                  value={field.question}
                  onChange={(e) => updateField(field.id, 'question', e.target.value)}
                  required
                />
              </div>
              <div style={{ flex: 2 }}>
                <label>Answer</label>
                <textarea
                  placeholder="e.g., Yes, we use AES-256 encryption for all sensitive data..."
                  value={field.answer}
                  onChange={(e) => updateField(field.id, 'answer', e.target.value)}
                  required
                />
              </div>
              {formFields.length > 1 && (
                <button
                  type="button"
                  onClick={() => removeField(field.id)}
                  className="btn-remove"
                  style={{
                    marginTop: '28px',
                    padding: '10px 16px',
                    background: 'linear-gradient(135deg, #ef4444 0%, #dc2626 100%)',
                    color: 'white',
                    border: 'none',
                    borderRadius: '10px',
                    cursor: 'pointer',
                    fontWeight: '600',
                    fontSize: '0.9rem',
                    transition: 'all 0.3s ease',
                    boxShadow: '0 2px 8px rgba(239, 68, 68, 0.3)'
                  }}
                  onMouseEnter={(e) => {
                    e.target.style.transform = 'translateY(-2px)';
                    e.target.style.boxShadow = '0 4px 12px rgba(239, 68, 68, 0.4)';
                  }}
                  onMouseLeave={(e) => {
                    e.target.style.transform = 'translateY(0)';
                    e.target.style.boxShadow = '0 2px 8px rgba(239, 68, 68, 0.3)';
                  }}
                >
                  <span style={{ fontSize: '1.1rem', marginRight: '6px' }}>✕</span>
                  Remove
                </button>
              )}
            </div>
          </div>
        ))}

        <div style={{ display: 'flex', gap: '10px', marginTop: '25px' }}>
          <button
            type="button"
            onClick={addField}
            style={{
              padding: '14px 28px',
              background: 'linear-gradient(135deg, #10b981 0%, #059669 100%)',
              color: 'white',
              border: 'none',
              borderRadius: '12px',
              cursor: 'pointer',
              fontWeight: '600',
              fontSize: '0.95rem',
              transition: 'all 0.3s ease',
              boxShadow: '0 4px 12px rgba(16, 185, 129, 0.3)',
              letterSpacing: '0.3px'
            }}
            onMouseEnter={(e) => {
              e.target.style.transform = 'translateY(-2px)';
              e.target.style.boxShadow = '0 6px 20px rgba(16, 185, 129, 0.4)';
            }}
            onMouseLeave={(e) => {
              e.target.style.transform = 'translateY(0)';
              e.target.style.boxShadow = '0 4px 12px rgba(16, 185, 129, 0.3)';
            }}
          >
            <span style={{ fontSize: '1.1rem', marginRight: '6px' }}>➕</span>
            Add Question
          </button>
        </div>

        <button 
          type="submit" 
          className="btn"
          disabled={loading}
          style={{ marginTop: '20px' }}
        >
          {loading ? (
            <>
              <span style={{ fontSize: '1.1rem', marginRight: '6px' }}>⏳</span>
              Analyzing...
            </>
          ) : (
            <>
              <span style={{ fontSize: '1.1rem', marginRight: '6px' }}>🚀</span>
              Analyze Form
            </>
          )}
        </button>
      </form>

      {loading && (
        <div className="loading">
          <div className="loading-spinner"></div>
          <p>
            <span style={{ fontSize: '1.3rem', marginRight: '8px', display: 'inline-block' }}>🤖</span>
            AI is analyzing your form responses...
          </p>
          <p style={{ fontSize: '0.9rem', marginTop: '10px', opacity: 0.7 }}>
            Extracting intent → Matching compliance docs → Generating report
          </p>
        </div>
      )}
    </div>
  );
}

export default FormInput;

