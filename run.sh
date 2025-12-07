#!/bin/bash

echo "🚀 Starting News Retrieval & AI Detection System"
echo "================================================"

# Start backend
echo ""
echo "📡 Starting Backend API on http://127.0.0.1:4000"
cd Backend
python3 api_server.py &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start frontend
echo ""
echo "🎨 Starting Frontend on http://localhost:5173"
cd ../Frontend/frontend
npm run dev &
FRONTEND_PID=$!

echo ""
echo "✅ System is running!"
echo "   Backend:  http://127.0.0.1:4000"
echo "   Frontend: http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop both servers"

# Wait for Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait
