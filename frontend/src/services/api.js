/**
 * API Service for Rockfall Sentinel Frontend
 * Handles all backend API calls
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

class ApiService {
  constructor() {
    this.baseUrl = API_BASE_URL;
  }

  /**
   * Generic fetch wrapper with error handling
   */
  async fetchApi(endpoint, options = {}) {
    const url = `${this.baseUrl}${endpoint}`;
    const config = {
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
      ...options,
    };

    try {
      const response = await fetch(url, config);
      
      if (!response.ok) {
        const error = await response.json().catch(() => ({}));
        throw new Error(error.detail || `API Error: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error(`API call failed: ${endpoint}`, error);
      throw error;
    }
  }

  // ============ Prediction & Alerts ============

  /**
   * Get AI rockfall risk prediction
   */
  async getPrediction(sensorData) {
    return this.fetchApi('/predict/', {
      method: 'POST',
      body: JSON.stringify(sensorData),
    });
  }

  /**
   * Get prediction history
   */
  async getPredictionHistory() {
    return this.fetchApi('/predict/history');
  }

  /**
   * Send multi-channel alert to workers
   */
  async sendAlert(alertData) {
    return this.fetchApi('/predict/alert', {
      method: 'POST',
      body: JSON.stringify(alertData),
    });
  }

  // ============ Voice Assistant ============

  /**
   * Query the AI voice assistant
   */
  async queryVoiceAssistant(query, language = 'en', mineId = null, sector = null) {
    return this.fetchApi('/voice/query', {
      method: 'POST',
      body: JSON.stringify({
        query,
        language,
        mine_id: mineId,
        sector,
      }),
    });
  }

  /**
   * Get greeting audio
   */
  getGreetingUrl() {
    return `${this.baseUrl}/voice/greeting`;
  }

  // ============ Mine Locations & Data ============

  /**
   * Get all mine locations
   */
  async getMineLocations() {
    return this.fetchApi('/mines/locations');
  }

  /**
   * Get specific mine details
   */
  async getMineById(mineId) {
    return this.fetchApi(`/mines/locations/${mineId}`);
  }

  /**
   * Get heatmap data for a mine
   */
  async getMineHeatmap(mineId) {
    return this.fetchApi(`/mines/heatmap/${mineId}`);
  }

  /**
   * Get live sensor data for a mine
   */
  async getLiveSensorData(mineId) {
    return this.fetchApi(`/mines/sensor-data/${mineId}`);
  }

  // ============ Analytics & Trends ============

  /**
   * Get analytics for all mines
   */
  async getMineAnalytics() {
    return this.fetchApi('/analytics/mines');
  }

  /**
   * Get trend data (rainfall vs incidents)
   */
  async getTrendData(days = 30) {
    return this.fetchApi(`/analytics/trends?days=${days}`);
  }

  /**
   * Get safety leaderboard
   */
  async getLeaderboard() {
    return this.fetchApi('/analytics/leaderboard');
  }

  /**
   * Get 24-hour risk timeline for a mine
   */
  async getRiskTimeline(mineId) {
    return this.fetchApi(`/analytics/risk-timeline/${mineId}`);
  }

  // ============ Health Check ============

  /**
   * Check API health
   */
  async healthCheck() {
    return this.fetchApi('/health');
  }
}

// Export singleton instance
export const apiService = new ApiService();
export default apiService;
