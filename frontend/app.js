const express = require('express');
const axios = require('axios');
const path = require('path');

const app = express();

const API_BASE_URL = process.env.API_BASE_URL || 'http://api:8000';

// axios instance with timeout (prevents hanging requests)
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 3000,
});

app.use(express.json());
app.use(express.static(path.join(__dirname, 'views')));

// ✅ Health endpoint (needed for containers & CI)
app.get('/health', async (req, res) => {
  try {
    await apiClient.get('/health');
    res.json({ status: 'ok' });
  } catch (err) {
    res.status(503).json({ status: 'api unavailable' });
  }
});

app.post('/submit', async (req, res) => {
  try {
    const response = await apiClient.post('/jobs');
    res.json(response.data);
  } catch (err) {
    res.status(502).json({
      error: 'failed to submit job',
    });
  }
});

app.get('/status/:id', async (req, res) => {
  try {
    const response = await apiClient.get(`/jobs/${req.params.id}`);
    res.json(response.data);
  } catch (err) {
    if (err.response && err.response.status === 404) {
      return res.status(404).json({ error: 'job not found' });
    }
    res.status(502).json({
      error: 'failed to fetch job status',
    });
  }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Frontend running on port ${PORT}`);
});
