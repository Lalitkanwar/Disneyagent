# The Vault of Legends

An immersive, magical chatbot portal featuring 5 legendary Disney visionaries as AI personas: Walt Disney, Roy O. Disney, Ub Iwerks, John Lasseter, and Steve Jobs.

## Design Aesthetic
**"Antigravity Enchantment"**
- **Luxury Dark Fantasy Theme:** Midnight navy, gold, pearl, pixie-dust teal, and crimson magic colors.
- **Aesthetic details:** Animated star field backdrop, film-grain noise overlay, smooth 3D hover effects, zero-gravity slow drift animations, and standard Disney Easter Eggs (Hidden Mickey SVG cursor).

## Repository Structure
```
├── client/          # Vite + React Frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── CharacterCard.jsx
│   │   │   ├── ChatBubble.jsx
│   │   │   └── ParticleField.jsx
│   │   ├── hooks/
│   │   │   └── useChat.js
│   │   ├── pages/
│   │   │   ├── LandingPage.jsx
│   │   │   └── ChatPage.jsx
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   └── package.json
└── server/          # Node.js + Express Backend
    ├── index.js
    ├── personas.js
    └── package.json
```

## Setup & Running the Application

### 1. Backend Server Setup
Navigate to the `server/` directory and install dependencies:
```bash
cd server
npm install
```

Create a `.env` file in the `server` directory and add your Anthropic Claude API Key:
```env
PORT=5000
CLIENT_URL=http://localhost:5173
ANTHROPIC_API_KEY=your_claude_api_key_here
```

Start the backend server in development mode:
```bash
npm run dev
```
*(The server will run on `http://localhost:5000`)*

### 2. Frontend React Setup
Navigate to the `client/` directory and install dependencies:
```bash
cd ../client
npm install
```

Start the frontend development server:
```bash
npm run dev
```
*(The Vite dev server will run on `http://localhost:5173`)*

Open your browser and navigate to `http://localhost:5173`.

### Offline Standalone Mode
The React frontend includes a built-in mock response generator in `useChat.js`. If the backend server is offline or not configured, the frontend gracefully falls back to mimicking the exact persona voice, tone, and character details in a simulated streaming response, ensuring full feature-rich demonstration capability immediately!
