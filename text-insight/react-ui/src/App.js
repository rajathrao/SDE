import React, { useState } from 'react';
import {
  Container,
  Box,
  Typography,
  TextField,
  Button,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Alert,
  FormGroup,
  FormControlLabel,
  Checkbox,
  LinearProgress,
  Grid,
  Paper,
} from '@mui/material';
import {
  SentimentSatisfiedAlt,
  Block,
  Warning,
  CheckCircle,
  Speed,
} from '@mui/icons-material';
import axios from 'axios';
import './App.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8080';

function App() {
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);
  const [stats, setStats] = useState(null);
  const [classifiers, setClassifiers] = useState({
    sentiment: true,
    spam: true,
    toxicity: true,
  });

  const handleClassify = async () => {
    if (!text.trim()) {
      setError('Please enter some text to classify');
      return;
    }

    setLoading(true);
    setError(null);
    setResults(null);

    try {
      const selectedClassifiers = Object.keys(classifiers).filter(
        (key) => classifiers[key]
      );

      const response = await axios.post(`${API_URL}/api/classify`, {
        text,
        classifiers: selectedClassifiers,
      });

      setResults(response.data);
      fetchStats();
    } catch (err) {
      setError(err.response?.data?.message || 'Failed to classify text');
    } finally {
      setLoading(false);
    }
  };

  const fetchStats = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/stats`);
      setStats(response.data);
    } catch (err) {
      console.error('Failed to fetch stats:', err);
    }
  };

  const handleClassifierToggle = (classifier) => {
    setClassifiers((prev) => ({
      ...prev,
      [classifier]: !prev[classifier],
    }));
  };

  const renderSentimentResult = (result) => {
    const colors = {
      POSITIVE: 'success',
      NEGATIVE: 'error',
      NEUTRAL: 'default',
    };

    return (
      <Card sx={{ mb: 2 }}>
        <CardContent>
          <Box display="flex" alignItems="center" mb={2}>
            <SentimentSatisfiedAlt sx={{ mr: 1 }} />
            <Typography variant="h6">Sentiment Analysis</Typography>
          </Box>
          
          <Chip
            label={result.label}
            color={colors[result.label]}
            size="large"
            sx={{ mb: 2 }}
          />
          
          <Typography variant="body2" color="text.secondary" gutterBottom>
            Confidence: {(result.confidence * 100).toFixed(1)}%
          </Typography>
          
          {result.scores && (
            <Box mt={2}>
              {Object.entries(result.scores).map(([label, score]) => (
                <Box key={label} mb={1}>
                  <Box display="flex" justifyContent="space-between" mb={0.5}>
                    <Typography variant="body2">{label}</Typography>
                    <Typography variant="body2">
                      {(score * 100).toFixed(1)}%
                    </Typography>
                  </Box>
                  <LinearProgress
                    variant="determinate"
                    value={score * 100}
                    color={colors[label]}
                  />
                </Box>
              ))}
            </Box>
          )}
        </CardContent>
      </Card>
    );
  };

  const renderSpamResult = (result) => {
    const isSpam = result.label === 'SPAM';
    
    return (
      <Card sx={{ mb: 2 }}>
        <CardContent>
          <Box display="flex" alignItems="center" mb={2}>
            <Block sx={{ mr: 1 }} />
            <Typography variant="h6">Spam Detection</Typography>
          </Box>
          
          <Chip
            label={result.label}
            color={isSpam ? 'error' : 'success'}
            icon={isSpam ? <Warning /> : <CheckCircle />}
            size="large"
            sx={{ mb: 2 }}
          />
          
          <Typography variant="body2" color="text.secondary">
            Confidence: {(result.confidence * 100).toFixed(1)}%
          </Typography>
          
          <LinearProgress
            variant="determinate"
            value={result.confidence * 100}
            color={isSpam ? 'error' : 'success'}
            sx={{ mt: 2 }}
          />
        </CardContent>
      </Card>
    );
  };

  const renderToxicityResult = (result) => {
    const isToxic = result.label === 'TOXIC';
    
    return (
      <Card sx={{ mb: 2 }}>
        <CardContent>
          <Box display="flex" alignItems="center" mb={2}>
            <Warning sx={{ mr: 1 }} />
            <Typography variant="h6">Toxicity Detection</Typography>
          </Box>
          
          <Chip
            label={result.label}
            color={isToxic ? 'error' : 'success'}
            icon={isToxic ? <Warning /> : <CheckCircle />}
            size="large"
            sx={{ mb: 2 }}
          />
          
          <Typography variant="body2" color="text.secondary">
            Confidence: {(result.confidence * 100).toFixed(1)}%
          </Typography>
          
          <LinearProgress
            variant="determinate"
            value={result.confidence * 100}
            color={isToxic ? 'error' : 'success'}
            sx={{ mt: 2 }}
          />
        </CardContent>
      </Card>
    );
  };

  return (
    <div className="App">
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Box textAlign="center" mb={4}>
          <Typography variant="h3" component="h1" gutterBottom>
            🔍 Text Insight
          </Typography>
          <Typography variant="subtitle1" color="text.secondary">
            Real-time text classification powered by ML
          </Typography>
        </Box>

        <Grid container spacing={3}>
          <Grid item xs={12} md={8}>
            <Paper elevation={3} sx={{ p: 3 }}>
              <TextField
                fullWidth
                multiline
                rows={6}
                label="Enter text to classify"
                placeholder="Type or paste your text here..."
                value={text}
                onChange={(e) => setText(e.target.value)}
                variant="outlined"
                sx={{ mb: 2 }}
              />

              <FormGroup row sx={{ mb: 2 }}>
                <FormControlLabel
                  control={
                    <Checkbox
                      checked={classifiers.sentiment}
                      onChange={() => handleClassifierToggle('sentiment')}
                    />
                  }
                  label="Sentiment"
                />
                <FormControlLabel
                  control={
                    <Checkbox
                      checked={classifiers.spam}
                      onChange={() => handleClassifierToggle('spam')}
                    />
                  }
                  label="Spam"
                />
                <FormControlLabel
                  control={
                    <Checkbox
                      checked={classifiers.toxicity}
                      onChange={() => handleClassifierToggle('toxicity')}
                    />
                  }
                  label="Toxicity"
                />
              </FormGroup>

              <Button
                variant="contained"
                size="large"
                fullWidth
                onClick={handleClassify}
                disabled={loading || !text.trim()}
              >
                {loading ? <CircularProgress size={24} /> : 'Classify Text'}
              </Button>

              {error && (
                <Alert severity="error" sx={{ mt: 2 }}>
                  {error}
                </Alert>
              )}

              {results && (
                <Box mt={4}>
                  <Typography variant="h5" gutterBottom>
                    Results
                  </Typography>
                  
                  <Box display="flex" alignItems="center" mb={2}>
                    <Speed sx={{ mr: 1, fontSize: 20 }} />
                    <Typography variant="body2" color="text.secondary">
                      Processing time: {results.processingTimeMs}ms
                    </Typography>
                  </Box>

                  {results.results.sentiment &&
                    renderSentimentResult(results.results.sentiment)}
                  {results.results.spam &&
                    renderSpamResult(results.results.spam)}
                  {results.results.toxicity &&
                    renderToxicityResult(results.results.toxicity)}
                </Box>
              )}
            </Paper>
          </Grid>

          <Grid item xs={12} md={4}>
            <Paper elevation={3} sx={{ p: 3 }}>
              <Typography variant="h6" gutterBottom>
                📊 Statistics
              </Typography>
              
              {stats ? (
                <>
                  <Box mb={2}>
                    <Typography variant="body2" color="text.secondary">
                      Total Requests
                    </Typography>
                    <Typography variant="h4">{stats.totalRequests}</Typography>
                  </Box>
                  
                  <Box mb={2}>
                    <Typography variant="body2" color="text.secondary">
                      Avg Processing Time
                    </Typography>
                    <Typography variant="h6">
                      {stats.averageProcessingTimeMs.toFixed(1)}ms
                    </Typography>
                  </Box>
                  
                  <Box mb={2}>
                    <Typography variant="body2" color="text.secondary">
                      Uptime
                    </Typography>
                    <Typography variant="h6">{stats.uptime}</Typography>
                  </Box>
                  
                  {Object.keys(stats.classificationCounts).length > 0 && (
                    <Box>
                      <Typography variant="body2" color="text.secondary" gutterBottom>
                        Classification Counts
                      </Typography>
                      {Object.entries(stats.classificationCounts).map(
                        ([key, value]) => (
                          <Box key={key} display="flex" justifyContent="space-between" mb={0.5}>
                            <Typography variant="body2">{key}:</Typography>
                            <Typography variant="body2" fontWeight="bold">
                              {value}
                            </Typography>
                          </Box>
                        )
                      )}
                    </Box>
                  )}
                </>
              ) : (
                <Button onClick={fetchStats} variant="outlined" fullWidth>
                  Load Statistics
                </Button>
              )}
            </Paper>

            <Paper elevation={3} sx={{ p: 3, mt: 2 }}>
              <Typography variant="h6" gutterBottom>
                💡 Examples
              </Typography>
              
              <Button
                fullWidth
                variant="outlined"
                size="small"
                sx={{ mb: 1 }}
                onClick={() => setText('I absolutely love this product! Amazing quality!')}
              >
                Positive Sentiment
              </Button>
              
              <Button
                fullWidth
                variant="outlined"
                size="small"
                sx={{ mb: 1 }}
                onClick={() => setText('CLICK HERE TO WIN $1000000!!! Limited time offer!!!')}
              >
                Spam Example
              </Button>
              
              <Button
                fullWidth
                variant="outlined"
                size="small"
                onClick={() => setText('You are an idiot and nobody likes you!')}
              >
                Toxic Example
              </Button>
            </Paper>
          </Grid>
        </Grid>
      </Container>
    </div>
  );
}

export default App;

