from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any
import uuid
from game import BlackjackGame

app = FastAPI(title="Blackjack API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

games: Dict[str, BlackjackGame] = {}


class BetRequest(BaseModel):
    amount: int


class GameResponse(BaseModel):
    success: bool
    message: str = ""
    error: str = ""
    game_state: Dict[str, Any] = {}


@app.post("/api/game/new")
async def create_new_game() -> Dict[str, str]:
    game_id = str(uuid.uuid4())
    games[game_id] = BlackjackGame()
    return {"game_id": game_id, "message": "New game created"}


@app.get("/api/game/{game_id}/state")
async def get_game_state(game_id: str) -> Dict[str, Any]:
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game = games[game_id]
    return {
        "success": True,
        "game_state": game.get_game_state()
    }


@app.post("/api/game/{game_id}/bet")
async def place_bet(game_id: str, bet_request: BetRequest) -> GameResponse:
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game = games[game_id]
    result = game.place_bet(bet_request.amount)
    
    return GameResponse(
        success=result["success"],
        message=result.get("message", ""),
        error=result.get("error", ""),
        game_state=game.get_game_state()
    )


@app.post("/api/game/{game_id}/deal")
async def deal_cards(game_id: str) -> GameResponse:
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game = games[game_id]
    result = game.deal_initial_cards()
    
    return GameResponse(
        success=result["success"],
        message=result.get("message", ""),
        error=result.get("error", ""),
        game_state=game.get_game_state()
    )


@app.post("/api/game/{game_id}/hit")
async def hit(game_id: str) -> GameResponse:
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game = games[game_id]
    result = game.hit()
    
    return GameResponse(
        success=result["success"],
        message=result.get("message", ""),
        error=result.get("error", ""),
        game_state=game.get_game_state()
    )


@app.post("/api/game/{game_id}/stand")
async def stand(game_id: str) -> GameResponse:
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game = games[game_id]
    result = game.stand()
    
    return GameResponse(
        success=result["success"],
        message=result.get("message", ""),
        error=result.get("error", ""),
        game_state=game.get_game_state()
    )


@app.post("/api/game/{game_id}/double")
async def double_down(game_id: str) -> GameResponse:
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game = games[game_id]
    result = game.double_down()
    
    return GameResponse(
        success=result["success"],
        message=result.get("message", ""),
        error=result.get("error", ""),
        game_state=game.get_game_state()
    )


@app.post("/api/game/{game_id}/new-hand")
async def new_hand(game_id: str) -> GameResponse:
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game = games[game_id]
    result = game.new_game()
    
    return GameResponse(
        success=result["success"],
        message=result.get("message", ""),
        error=result.get("error", ""),
        game_state=game.get_game_state()
    )


@app.delete("/api/game/{game_id}")
async def delete_game(game_id: str) -> Dict[str, str]:
    if game_id not in games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    del games[game_id]
    return {"message": "Game deleted"}


@app.get("/")
async def root():
    return {"message": "Blackjack API is running"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)