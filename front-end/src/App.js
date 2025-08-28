import React, { useState, useEffect, useCallback } from 'react';
import './App.css';

const API_BASE = 'http://localhost:8000/api';

const suits = {
  hearts: '♥️',
  diamonds: '♦️',
  clubs: '♣️',
  spades: '♠️'
};

function Card({ suit, rank }) {
  const isRed = suit === 'hearts' || suit === 'diamonds';
  return (
    <div className={`card ${isRed ? 'red' : 'black'}`}>
      <div className="card-rank">{rank}</div>
      <div className="card-suit">{suits[suit]}</div>
    </div>
  );
}

function Hand({ cards, title, value, isHidden = false }) {
  return (
    <div className="hand">
      <h3>{title} {value !== undefined && `(${value})`}</h3>
      <div className="cards">
        {cards.map((card, index) => (
          <Card key={index} suit={card.suit} rank={card.rank} />
        ))}
        {isHidden && cards.length > 1 && (
          <div className="card card-hidden">🂠</div>
        )}
      </div>
    </div>
  );
}

function App() {
  const [gameId, setGameId] = useState(null);
  const [gameState, setGameState] = useState({
    phase: 'betting',
    message: 'Creating new game...',
    player: {
      chips: 1000,
      current_bet: 0,
      hand: [],
      hand_value: 0
    },
    dealer: {
      hand: [],
      hand_value: 0
    }
  });
  const [betAmount, setBetAmount] = useState(10);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const apiCall = useCallback(async (endpoint, method = 'GET', body = null) => {
    setLoading(true);
    setError(null);
    
    try {
      const config = {
        method,
        headers: {
          'Content-Type': 'application/json',
        },
      };
      
      if (body) {
        config.body = JSON.stringify(body);
      }
      
      const response = await fetch(`${API_BASE}${endpoint}`, config);
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      
      const data = await response.json();
      
      if (!data.success && data.error) {
        throw new Error(data.error);
      }
      
      return data;
    } catch (err) {
      setError(err.message);
      console.error('API call failed:', err);
      return null;
    } finally {
      setLoading(false);
    }
  }, []);

  const updateGameState = useCallback(async () => {
    if (!gameId) return;
    
    const data = await apiCall(`/game/${gameId}/state`);
    if (data && data.game_state) {
      setGameState(data.game_state);
    }
  }, [gameId, apiCall]);

  const createNewGame = useCallback(async () => {
    const data = await apiCall('/game/new', 'POST');
    if (data && data.game_id) {
      setGameId(data.game_id);
      return data.game_id;
    }
    return null;
  }, [apiCall]);

  const placeBet = async () => {
    if (!gameId || betAmount > gameState.player.chips) {
      setError('Invalid bet amount or insufficient chips');
      return;
    }

    const data = await apiCall(`/game/${gameId}/bet`, 'POST', { amount: betAmount });
    if (data && data.game_state) {
      setGameState(data.game_state);
    }
  };

  const dealCards = async () => {
    if (!gameId) return;
    
    const data = await apiCall(`/game/${gameId}/deal`, 'POST');
    if (data && data.game_state) {
      setGameState(data.game_state);
    }
  };

  const hit = async () => {
    if (!gameId) return;
    
    const data = await apiCall(`/game/${gameId}/hit`, 'POST');
    if (data && data.game_state) {
      setGameState(data.game_state);
    }
  };

  const stand = async () => {
    if (!gameId) return;
    
    const data = await apiCall(`/game/${gameId}/stand`, 'POST');
    if (data && data.game_state) {
      setGameState(data.game_state);
    }
  };

  const doubleDown = async () => {
    if (!gameId) return;
    
    const data = await apiCall(`/game/${gameId}/double`, 'POST');
    if (data && data.game_state) {
      setGameState(data.game_state);
    }
  };

  const newHand = async () => {
    if (!gameId) return;
    
    const data = await apiCall(`/game/${gameId}/new-hand`, 'POST');
    if (data && data.game_state) {
      setGameState(data.game_state);
    }
  };

  const startNewGame = async () => {
    await placeBet();
    setTimeout(async () => {
      await dealCards();
    }, 500);
  };

  useEffect(() => {
    createNewGame().then(newGameId => {
      if (newGameId) {
        updateGameState();
      }
    });
  }, []);

  useEffect(() => {
    if (gameId) {
      updateGameState();
    }
  }, [gameId, updateGameState]);

  const canDoubleDown = gameState.player.hand.length === 2 && 
                       gameState.player.chips >= gameState.player.current_bet &&
                       gameState.phase === 'playing';

  return (
    <div className="App">
      <header className="App-header">
        <h1>🂡 House of Cards 🂡</h1>
        <h2>Blackjack Simulator</h2>
      </header>
      
      <main className="game-area">
        {error && (
          <div className="error-message">
            Error: {error}
            <button onClick={() => setError(null)}>×</button>
          </div>
        )}
        
        <div className="game-info">
          <p>Chips: ${gameState.player.chips}</p>
          <p>Current Bet: ${gameState.player.current_bet}</p>
          <p className="message">{gameState.message}</p>
          {gameState.shoe && (
            <p className="shoe-info">Cards remaining: {gameState.shoe.cards_remaining}</p>
          )}
        </div>

        <div className="hands">
          <Hand 
            cards={gameState.dealer.hand} 
            title="Dealer" 
            value={gameState.dealer.hand_value}
            isHidden={gameState.phase === 'playing'}
          />
          <Hand 
            cards={gameState.player.hand} 
            title="Player" 
            value={gameState.player.hand_value}
          />
        </div>

        <div className="controls">
          {gameState.phase === 'betting' && (
            <div className="betting-controls">
              <input
                type="number"
                value={betAmount}
                onChange={(e) => setBetAmount(Number(e.target.value))}
                min="1"
                max={gameState.player.chips}
                disabled={loading}
              />
              <button 
                onClick={startNewGame} 
                disabled={loading || betAmount > gameState.player.chips}
              >
                {loading ? 'Dealing...' : 'Deal Cards'}
              </button>
            </div>
          )}

          {gameState.phase === 'playing' && (
            <div className="game-controls">
              <button onClick={hit} disabled={loading}>
                {loading ? 'Hitting...' : 'Hit'}
              </button>
              <button onClick={stand} disabled={loading}>
                {loading ? 'Standing...' : 'Stand'}
              </button>
              {canDoubleDown && (
                <button onClick={doubleDown} disabled={loading}>
                  {loading ? 'Doubling...' : 'Double Down'}
                </button>
              )}
            </div>
          )}

          {gameState.phase === 'finished' && (
            <button onClick={newHand} disabled={loading}>
              {loading ? 'Starting...' : 'New Hand'}
            </button>
          )}
        </div>
        
        {loading && (
          <div className="loading-indicator">
            <div className="spinner"></div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;