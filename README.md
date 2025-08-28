# House of Cards - Blackjack Simulator

A full-stack blackjack simulator built with Python FastAPI backend and React frontend. This project showcases modern web development practices and follows standard blackjack rules.

## Project Structure

```
house-of-cards/
├── server/          # Python FastAPI backend
├── front-end/       # React frontend
├── tests/           # Test files
└── README.md        # This file
```

## Features

- **Full Blackjack Gameplay**: Standard blackjack rules with proper dealer logic
- **6-Deck Shoe**: Simulates casino-style card dealing with shuffle management
- **Betting System**: Chip management with configurable bet amounts
- **Double Down**: Advanced gameplay option when conditions are met
- **Real-time Game State**: Backend manages complete game state
- **Modern UI**: Responsive React interface with casino aesthetics
- **API-Driven**: RESTful API with comprehensive game endpoints

## Backend Classes

- **Card**: Represents individual playing cards with suit and rank
- **Deck**: Standard 52-card deck with shuffling and dealing
- **Shoe**: Contains 6 decks, manages casino-style card shoe
- **Player**: Handles player state, betting, and hand management
- **Dealer**: Extends Player with dealer-specific logic (hits soft 17)
- **BlackjackGame**: Core game engine managing game flow and rules

## Quick Start

### Prerequisites

- Python 3.8+ 
- Node.js 14+
- npm or yarn

### Backend Setup

1. Navigate to server directory:
   ```bash
   cd server
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the API server:
   ```bash
   python start.py
   ```
   
   The backend will be available at `http://localhost:8000`
   API documentation at `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to frontend directory:
   ```bash
   cd front-end
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the React development server:
   ```bash
   npm start
   ```
   
   The frontend will be available at `http://localhost:3000`

### Playing the Game

1. Start both backend and frontend servers
2. Open `http://localhost:3000` in your browser
3. Place your bet and click "Deal Cards"
4. Use Hit, Stand, or Double Down to play your hand
5. The dealer will automatically play according to standard rules
6. Click "New Hand" to play again

## API Endpoints

- `POST /api/game/new` - Create new game session
- `GET /api/game/{id}/state` - Get current game state
- `POST /api/game/{id}/bet` - Place bet
- `POST /api/game/{id}/deal` - Deal initial cards
- `POST /api/game/{id}/hit` - Player hits
- `POST /api/game/{id}/stand` - Player stands
- `POST /api/game/{id}/double` - Player doubles down
- `POST /api/game/{id}/new-hand` - Start new hand

## Dealer Rules

The dealer follows standard casino blackjack rules:
- Hits on 16 and below
- Hits on soft 17
- Stands on hard 17 and above
- Reference: https://chipy.com/academy/blackjack/blackjack-dealer-rules

## Technology Stack

- **Backend**: Python, FastAPI, Pydantic, Uvicorn
- **Frontend**: React, JavaScript (ES6+), CSS3
- **Architecture**: RESTful API, Component-based UI
- **Development**: Hot reload, CORS support, Error handling