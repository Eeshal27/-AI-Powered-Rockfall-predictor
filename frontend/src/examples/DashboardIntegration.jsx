/**
 * Example: Dashboard Integration with Backend API
 * This shows how to integrate the Rockfall Sentinel API into your React components
 */

import { useEffect, useMemo, useState } from 'react';
import apiService from '../services/api';

export default function DashboardIntegration() {
  const [mineLocations, setMineLocations] = useState([]);
  const [selectedMine, setSelectedMine] = useState(null);
  const [sensorData, setSensorData] = useState(null);
  const [prediction, setPrediction] = useState(null);
  const [riskTimeline, setRiskTimeline] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [alertStatus, setAlertStatus] = useState('');

  // Load mine locations on component mount
  useEffect(() => {
    loadMineLocations();
  }, []);

  // Load sensor data every 5 seconds for selected mine
  useEffect(() => {
    if (selectedMine) {
      loadSensorData(selectedMine.id);
      const interval = setInterval(() => {
        loadSensorData(selectedMine.id);
      }, 5000);
      return () => clearInterval(interval);
    }
  }, [selectedMine]);

  useEffect(() => {
    if (selectedMine) {
      loadRiskTimeline(selectedMine.id);
    }
  }, [selectedMine]);

  /**
   * Load all mine locations
   */
  const loadMineLocations = async () => {
    try {
      setLoading(true);
      const locations = await apiService.getMineLocations();
      setMineLocations(locations);
      if (locations.length > 0) {
        setSelectedMine(locations[0]);
      }
      setError(null);
    } catch (err) {
      setError('Failed to load mine locations: ' + err.message);
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  /**
   * Load live sensor data for a mine
   */
  const loadSensorData = async (mineId) => {
    try {
      const data = await apiService.getLiveSensorData(mineId);
      setSensorData(data);
      
      // Automatically get prediction when sensor data updates
      await getPrediction(data.sensors);
    } catch (err) {
      console.error('Failed to load sensor data:', err);
    }
  };

  /**
   * Get AI prediction based on sensor data
   */
  const getPrediction = async (sensors) => {
    try {
      const predictionData = {
        vibration_level: sensors.vibration.value,
        rainfall_mm: sensors.rainfall.value,
        mine_id: selectedMine?.id,
        sector: 'Sector A',
        slope_angle: sensors.slope_angle?.value,
        crack_width: sensors.crack_width?.value,
        groundwater_level: sensors.groundwater_level?.value,
        temperature: sensors.temperature?.value,
        humidity: sensors.humidity?.value,
      };

      const result = await apiService.getPrediction(predictionData);
      setPrediction(result);
      setAlertStatus(result.should_evacuate ? 'Immediate action required' : 'Monitoring in progress');

      // If high risk, trigger alert
      if (result.should_evacuate) {
        handleHighRiskAlert(result);
      }
    } catch (err) {
      console.error('Failed to get prediction:', err);
    }
  };

  /**
   * Load 24-hour risk timeline
   */
  const loadRiskTimeline = async (mineId) => {
    try {
      const timeline = await apiService.getRiskTimeline(mineId);
      setRiskTimeline(timeline.timeline);
    } catch (err) {
      console.error('Failed to load risk timeline:', err);
    }
  };

  /**
   * Handle high risk alert
   */
  const handleHighRiskAlert = async (predictionResult) => {
    // Play siren sound
    const audio = new Audio('/siren.mp3');
    audio.play().catch(console.error);

    // Send alerts to workers
    try {
      const alertData = {
        mine_id: selectedMine?.id,
        sector: 'Sector A',
        risk_level: predictionResult.risk_level,
        message: `ALERT: ${predictionResult.risk_level.toUpperCase()} risk detected! ${predictionResult.precautionary_measures[0]}`,
        channels: predictionResult.alert_channels,
        worker_phones: ['+919876543210', '+919876543211'], // Replace with actual worker phones
      };

      const response = await apiService.sendAlert(alertData);
      setAlertStatus(`Alert sent to ${response.alerts_sent} recipients`);
      console.log('Alert sent:', response);
    } catch (err) {
      console.error('Failed to send alert:', err);
      setAlertStatus('Alert dispatch failed');
    }
  };

  /**
   * Query voice assistant
   */
  const askVoiceAssistant = async (query) => {
    try {
      const response = await apiService.queryVoiceAssistant(
        query,
        'en', // or 'hi' for Hindi
        selectedMine?.id,
        'Sector A'
      );
      
      // Display response
      alert(response.text);
      
      // If audio is available, play it
      if (response.audio_url) {
        const audio = new Audio(response.audio_url);
        audio.play();
      }
    } catch (err) {
      console.error('Voice assistant error:', err);
    }
  };

  // Risk level color mapping
  const getRiskColor = (level) => {
    const colors = {
      low: 'text-green-500',
      medium: 'text-yellow-500',
      high: 'text-orange-500',
      critical: 'text-red-500',
    };
    return colors[level] || 'text-gray-500';
  };

  const latestRiskPoint = useMemo(() => riskTimeline[riskTimeline.length - 1], [riskTimeline]);

  if (loading) {
    return (
      <div className="dashboard-shell" style={{ display: 'grid', placeItems: 'center', minHeight: '100vh' }}>
        <div className="card">Loading dashboard...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="dashboard-shell" style={{ display: 'grid', placeItems: 'center', minHeight: '100vh', padding: '1rem' }}>
        <div className="card" style={{ color: '#fca5a5' }}>{error}</div>
      </div>
    );
  }

  return (
    <div className="dashboard-shell">
      <div className="container" style={{ padding: '1rem' }}>
        <div className="hero" style={{ marginBottom: '1.25rem' }}>
          <div className="badge-row">
            <span className="badge">AI + IoT Safety</span>
            <span className="badge">FastAPI Connected</span>
            <span className="badge">ML Risk Prediction</span>
          </div>
          <h1>Rockfall Sentinel Dashboard</h1>
          <p className="subtle">Predict • Prevent • Protect</p>
        </div>

        <div className="card" style={{ marginBottom: '1.25rem' }}>
          <div className="select-row">
            <div>
              <h2 style={{ marginBottom: '0.35rem' }}>Select Mine</h2>
              <p className="subtle" style={{ margin: 0 }}>Live sensor stream, prediction, and alerts update automatically.</p>
            </div>
            <select
              value={selectedMine?.id || ''}
              onChange={(e) => {
                const mine = mineLocations.find((m) => m.id === e.target.value);
                setSelectedMine(mine);
              }}
            >
              {mineLocations.map((mine) => (
                <option key={mine.id} value={mine.id}>
                  {mine.name} — Safety {mine.safety_score}
                </option>
              ))}
            </select>
          </div>
        </div>

        <div className="dashboard-grid">
          <section className="card">
            <h2>🤖 AI Prediction</h2>
            {prediction ? (
              <>
                <div style={{ marginBottom: '1rem' }}>
                  <div style={{ fontSize: 'clamp(2.5rem, 8vw, 4.75rem)', fontWeight: 800 }} className={getRiskColor(prediction.risk_level)}>
                    {prediction.risk_percentage.toFixed(1)}%
                  </div>
                  <div style={{ fontSize: '1.1rem', marginTop: '0.35rem', textTransform: 'capitalize' }}>
                    {prediction.risk_level} risk
                  </div>
                  <div className="subtle" style={{ marginTop: '0.25rem' }}>
                    Confidence {(prediction.confidence * 100).toFixed(1)}%
                  </div>
                </div>

                <div style={{ marginBottom: '1rem' }}>
                  <h3>Risk factors</h3>
                  {Object.entries(prediction.factors).map(([factor, value]) => (
                    <div key={factor} style={{ marginBottom: '0.9rem' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', gap: '1rem', fontSize: '0.95rem' }}>
                        <span style={{ textTransform: 'capitalize' }}>{factor.replace('_', ' ')}</span>
                        <span>{value.toFixed(1)}%</span>
                      </div>
                      <div style={{ width: '100%', height: '8px', borderRadius: '999px', background: '#1f2937', overflow: 'hidden', marginTop: '0.35rem' }}>
                        <div style={{ width: `${value}%`, height: '100%', background: 'linear-gradient(90deg, #22d3ee, #38bdf8)' }} />
                      </div>
                    </div>
                  ))}
                </div>

                <div>
                  <h3>Precautionary measures</h3>
                  <ol style={{ margin: 0, paddingLeft: '1.15rem', color: '#cbd5e1' }}>
                    {prediction.precautionary_measures.slice(0, 4).map((measure) => (
                      <li key={measure} style={{ marginBottom: '0.45rem' }}>{measure}</li>
                    ))}
                  </ol>
                </div>
              </>
            ) : (
              <p className="subtle">Loading prediction...</p>
            )}
          </section>

          <section className="card">
            <h2>📡 Live Sensor Data</h2>
            {sensorData ? (
              <div className="stack-on-mobile">
                <div>
                  {Object.entries(sensorData.sensors).map(([sensor, data]) => {
                    const isHot = typeof data.threshold === 'number' && data.value > data.threshold;
                    return (
                      <div key={sensor} style={{ padding: '0.8rem 0', borderBottom: '1px solid rgba(148, 163, 184, 0.12)' }}>
                        <div style={{ display: 'flex', justifyContent: 'space-between', gap: '1rem' }}>
                          <span style={{ textTransform: 'capitalize', fontSize: '0.95rem' }}>{sensor.replace('_', ' ')}</span>
                          <strong style={{ color: isHot ? '#f87171' : '#4ade80' }}>{data.value} {data.unit}</strong>
                        </div>
                        {data.threshold && (
                          <div className="subtle" style={{ fontSize: '0.8rem', marginTop: '0.25rem' }}>
                            Threshold: {data.threshold} {data.unit}
                          </div>
                        )}
                      </div>
                    );
                  })}
                </div>

                <div>
                  <h3>24h Risk Timeline</h3>
                  {latestRiskPoint ? (
                    <div className="card" style={{ padding: '1rem', background: 'rgba(2, 6, 23, 0.55)' }}>
                      <div style={{ fontSize: '2rem', fontWeight: 800 }}>{latestRiskPoint.risk_percentage.toFixed(1)}%</div>
                      <div className="subtle">Latest hour: {latestRiskPoint.hour}</div>
                      <div style={{ marginTop: '0.75rem' }}>Level: {latestRiskPoint.risk_level}</div>
                    </div>
                  ) : (
                    <p className="subtle">Timeline loading...</p>
                  )}

                  <div className="subtle" style={{ marginTop: '0.75rem', fontSize: '0.85rem' }}>
                    Last updated: {sensorData ? new Date(sensorData.timestamp).toLocaleTimeString() : '—'}
                  </div>
                </div>
              </div>
            ) : (
              <p className="subtle">Loading sensor data...</p>
            )}
          </section>

          <section className="card">
            <h2>🗣️ Voice Assistant</h2>
            <div className="button-stack">
              <button onClick={() => askVoiceAssistant('What is the current risk level?')} style={{ background: 'linear-gradient(135deg, #06b6d4, #0284c7)' }}>
                Check Risk Status
              </button>
              <button onClick={() => askVoiceAssistant('How do I evacuate?')} style={{ background: 'linear-gradient(135deg, #f97316, #ea580c)' }}>
                Evacuation Procedure
              </button>
              <button onClick={() => askVoiceAssistant('What is the weather condition?')} style={{ background: 'linear-gradient(135deg, #3b82f6, #2563eb)' }}>
                Weather Info
              </button>
              <button onClick={() => askVoiceAssistant('Emergency help needed')} style={{ background: 'linear-gradient(135deg, #ef4444, #b91c1c)' }}>
                🆘 Emergency Help
              </button>
            </div>

            <div className="card" style={{ marginTop: '1rem', padding: '1rem', background: 'rgba(2, 6, 23, 0.55)' }}>
              <p style={{ margin: 0, color: '#94a3b8', fontSize: '0.92rem' }}>
                Supports English and Hindi voice queries for risk, evacuation, weather, and emergency help.
              </p>
            </div>

            <div style={{ marginTop: '1rem' }}>
              <h3>Live status</h3>
              <div className="badge-row">
                <span className="badge">{alertStatus || 'Waiting for sensor update'}</span>
                <span className="badge">{selectedMine?.name || 'No mine selected'}</span>
              </div>
            </div>
          </section>
        </div>

        {prediction?.should_evacuate && (
          <div className="card footer-alert" style={{ background: 'linear-gradient(90deg, #dc2626, #ef4444)', borderColor: 'rgba(248, 113, 113, 0.35)' }}>
            🚨 EVACUATION ALERT: {prediction.precautionary_measures[0]}
          </div>
        )}
      </div>
    </div>
  );
}
