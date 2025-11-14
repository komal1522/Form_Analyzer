import React from 'react';

function AnalysisReport({ result }) {
  const { intent_analysis, matched_documents, compliance_score, recommendations } = result;

  // Determine score color using refreshing color psychology
  // Mint green (fresh/success) for high scores, Sky blue (calm/balanced) for medium, Soft peach (gentle attention) for low
  const getScoreColor = (score) => {
    if (score >= 0.8) return '#10b981'; // Mint green - fresh, success, growth
    if (score >= 0.6) return '#06b6d4'; // Sky blue - calm, balanced, refreshing
    return '#fb7185'; // Soft peach - gentle attention, refreshing warmth
  };

  const scoreColor = getScoreColor(compliance_score);
  const scorePercentage = (compliance_score * 100).toFixed(0);

  return (
    <div className="card" style={{ animation: 'fadeIn 0.6s ease-out' }}>
      <h2 className="card-title">
        <span>📊</span>
        <span>Analysis Report</span>
      </h2>

      {/* Compliance Score */}
      <div className="compliance-score" style={{ 
        background: `linear-gradient(135deg, ${scoreColor}20 0%, ${scoreColor}10 100%)`,
        border: `2px solid ${scoreColor}40`,
        color: '#1e293b'
      }}>
        <h3 style={{ color: '#1e293b' }}>Compliance Score</h3>
        <div className="score-value" style={{ 
          color: scoreColor,
          fontSize: '5rem',
          fontWeight: '800'
        }}>
          {scorePercentage}%
        </div>
        <div style={{ 
          marginTop: '15px',
          fontSize: '0.9rem',
          color: '#1e293b',
          fontWeight: '600',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          gap: '8px'
        }}>
          <span style={{ fontSize: '1.2rem', lineHeight: '1' }}>
            {scorePercentage >= 80 ? '✅' : 
             scorePercentage >= 60 ? '⚠️' : 
             '❌'}
          </span>
          <span>
            {scorePercentage >= 80 ? 'Excellent Compliance' : 
             scorePercentage >= 60 ? 'Good Compliance' : 
             'Needs Improvement'}
          </span>
        </div>
        <p style={{ marginTop: '10px', color: '#475569' }}>Based on AI analysis of your responses</p>
      </div>

      {/* Intent Analysis */}
      <div className="report-section">
        <h3>
          <span>🎯</span>
          <span>Intent Analysis</span>
        </h3>
        <div className="intent-box">
          <div style={{ marginBottom: '15px' }}>
            <div style={{ 
              fontSize: '0.85rem', 
              color: '#06b6d4', 
              fontWeight: 600,
              textTransform: 'uppercase',
              letterSpacing: '1px',
              marginBottom: '8px'
            }}>Main Intent</div>
            <p style={{ fontSize: '1.1rem', fontWeight: 600, color: '#1e293b' }}>
              {intent_analysis.intent}
            </p>
          </div>
          <div style={{ marginTop: '20px', paddingTop: '20px', borderTop: '1px solid #e2e8f0' }}>
            <div style={{ 
              fontSize: '0.85rem', 
              color: '#06b6d4', 
              fontWeight: 600,
              textTransform: 'uppercase',
              letterSpacing: '1px',
              marginBottom: '8px'
            }}>Summary</div>
            <p style={{ color: '#334155', lineHeight: '1.6' }}>{intent_analysis.summary}</p>
          </div>
          {intent_analysis.categories && intent_analysis.categories.length > 0 && (
            <div style={{ marginTop: '15px' }}>
              <strong style={{ color: '#1e293b' }}>Categories:</strong>
              <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap', marginTop: '8px' }}>
                {intent_analysis.categories.map((cat, idx) => (
                  <span
                    key={idx}
                    style={{
                      background: '#06b6d4',
                      color: 'white',
                      padding: '4px 12px',
                      borderRadius: '20px',
                      fontSize: '0.85rem'
                    }}
                  >
                    {cat}
                  </span>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Matched Documents */}
      {matched_documents && matched_documents.length > 0 && (
        <div className="report-section">
          <h3>
            <span>📚</span>
            <span>Matched Compliance Documents</span>
            <span style={{ 
              fontSize: '0.9rem', 
              fontWeight: 400, 
              color: '#718096',
              marginLeft: '10px'
            }}>
              ({matched_documents.length} found)
            </span>
          </h3>
          <div className="matched-docs">
            {matched_documents.map((doc, idx) => (
              <div key={idx} className="doc-card" style={{ animationDelay: `${idx * 0.1}s` }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '12px' }}>
                  <h4>{doc.document_name}</h4>
                  <div className="score">
                    {(doc.relevance_score * 100).toFixed(0)}%
                  </div>
                </div>
                {doc.matched_sections && doc.matched_sections.length > 0 && (
                  <div style={{ marginTop: '10px' }}>
                    <strong style={{ color: '#1e293b' }}>Matched Sections:</strong>
                    <ul style={{ marginTop: '8px', paddingLeft: '20px' }}>
                      {doc.matched_sections.slice(0, 2).map((section, sIdx) => (
                        <li key={sIdx} style={{ marginBottom: '5px', color: '#334155', lineHeight: '1.6' }}>
                          {section.substring(0, 150)}...
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
                {doc.reason && (
                  <p style={{ marginTop: '10px', fontSize: '0.9rem', color: '#475569', lineHeight: '1.6' }}>
                    {doc.reason}
                  </p>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recommendations */}
      {recommendations && recommendations.length > 0 && (
        <div className="report-section">
          <h3>💡 Recommendations</h3>
          <ul className="recommendations">
            {recommendations.map((rec, idx) => (
              <li key={idx}>{rec}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default AnalysisReport;

