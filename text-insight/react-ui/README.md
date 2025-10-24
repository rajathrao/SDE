# React UI

Modern React frontend for Text Insight with Material-UI components.

## Features

- **Material-UI**: Beautiful, responsive components
- **Real-time Classification**: Instant text analysis
- **Interactive Results**: Visual feedback with progress bars
- **Statistics Dashboard**: Track usage and performance
- **Example Texts**: Quick test buttons
- **Responsive Design**: Works on mobile and desktop

## Tech Stack

- React 18
- Material-UI 5
- Axios (HTTP client)
- Create React App

## Local Development

### Prerequisites
- Node.js 18+
- npm or yarn

### Setup

```bash
# Install dependencies
npm install

# Start development server
npm start
```

The app will open at `http://localhost:3000`

### Configuration

Create a `.env` file:
```
REACT_APP_API_URL=http://localhost:8080
```

## Build for Production

```bash
# Create optimized production build
npm run build

# The build folder contains the production-ready app
```

## Docker

```bash
# Build image
docker build -t text-insight-ui:latest .

# Run container
docker run -p 3000:80 text-insight-ui:latest

# Visit http://localhost:3000
```

## Features Breakdown

### 1. Text Input
- Multi-line text area
- Character validation (1-5000 chars)
- Clear placeholder text

### 2. Classifier Selection
- Checkboxes to enable/disable classifiers
- Sentiment, Spam, Toxicity options
- Can select multiple or single

### 3. Results Display
- **Sentiment**: Shows label, confidence, and score breakdown for all classes
- **Spam**: Binary classification with confidence bar
- **Toxicity**: Binary classification with confidence bar
- Processing time display

### 4. Statistics Panel
- Total requests count
- Average processing time
- Service uptime
- Per-classifier counts

### 5. Example Buttons
- Quick test examples
- Positive sentiment example
- Spam example
- Toxic example

## Component Structure

```jsx
App.js (Main Component)
├── Text Input Section
│   ├── TextField (multiline)
│   ├── Classifier Checkboxes
│   └── Classify Button
├── Results Section
│   ├── Sentiment Card
│   ├── Spam Card
│   └── Toxicity Card
└── Sidebar
    ├── Statistics Panel
    └── Example Buttons
```

## API Integration

### Classification Request
```javascript
const response = await axios.post(`${API_URL}/api/classify`, {
  text: "Sample text",
  classifiers: ["sentiment", "spam", "toxicity"]
});

// Response structure
{
  text: "Sample text",
  results: {
    sentiment: { label: "POSITIVE", confidence: 0.95, scores: {...} },
    spam: { label: "NOT_SPAM", confidence: 0.88 },
    toxicity: { label: "SAFE", confidence: 0.92 }
  },
  processingTimeMs: 45
}
```

### Statistics Request
```javascript
const response = await axios.get(`${API_URL}/api/stats`);

// Response structure
{
  totalRequests: 152,
  classificationCounts: { sentiment: 152, spam: 100, toxicity: 85 },
  averageProcessingTimeMs: 42.5,
  uptime: "1h 23m 45s"
}
```

## Styling

- Material-UI theme system
- Responsive grid layout
- Gradient background
- Cards with elevation
- Color-coded results (green=positive, red=negative)

## Error Handling

```javascript
try {
  const response = await axios.post(...);
  setResults(response.data);
} catch (err) {
  setError(err.response?.data?.message || 'Failed to classify text');
}
```

## State Management

```javascript
const [text, setText] = useState('');
const [loading, setLoading] = useState(false);
const [results, setResults] = useState(null);
const [error, setError] = useState(null);
const [stats, setStats] = useState(null);
const [classifiers, setClassifiers] = useState({
  sentiment: true,
  spam: true,
  toxicity: true
});
```

## What You Learn

1. **React Hooks**: useState for state management
2. **Async Operations**: Axios, loading states, error handling
3. **Material-UI**: Cards, Buttons, TextField, Chips, Progress bars
4. **Responsive Design**: Grid system, mobile-first approach
5. **API Integration**: REST API calls, request/response handling
6. **User Experience**: Loading indicators, error messages, feedback

## Extending

### Add New Classifier
1. Add to checkboxes:
```jsx
<FormControlLabel
  control={<Checkbox checked={classifiers.newClassifier} />}
  label="New Classifier"
/>
```

2. Create render function:
```jsx
const renderNewClassifierResult = (result) => {
  return (
    <Card>
      <CardContent>
        {/* Your UI */}
      </CardContent>
    </Card>
  );
};
```

3. Display in results:
```jsx
{results.results.newClassifier && 
  renderNewClassifierResult(results.results.newClassifier)}
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Performance

- Lazy loading for better initial load
- Optimized production build
- Code splitting
- Asset optimization

