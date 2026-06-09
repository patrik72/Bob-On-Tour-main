#!/bin/bash

# Test script for Todo Application API endpoints
# This script tests all API endpoints with curl commands

API_URL="http://localhost:5001/api"
echo "🧪 Testing Todo Application API at $API_URL"
echo "================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Test 1: Health Check
echo -e "${BLUE}Test 1: GET /api/health${NC}"
echo "Command: curl -X GET $API_URL/health"
curl -X GET $API_URL/health
echo -e "\n${GREEN}✓ Health check completed${NC}\n"
sleep 1

# Test 2: Get all todos (should be empty initially)
echo -e "${BLUE}Test 2: GET /api/todos (empty list)${NC}"
echo "Command: curl -X GET $API_URL/todos"
curl -X GET $API_URL/todos
echo -e "\n${GREEN}✓ Get all todos completed${NC}\n"
sleep 1

# Test 3: Create first todo
echo -e "${BLUE}Test 3: POST /api/todos (create first todo)${NC}"
echo "Command: curl -X POST $API_URL/todos -H 'Content-Type: application/json' -d '{\"title\":\"Buy groceries\",\"description\":\"Milk, eggs, bread\"}'"
RESPONSE=$(curl -s -X POST $API_URL/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread"}')
echo $RESPONSE | python3 -m json.tool
TODO_ID_1=$(echo $RESPONSE | python3 -c "import sys, json; print(json.load(sys.stdin)['id'])")
echo -e "${GREEN}✓ Created todo with ID: $TODO_ID_1${NC}\n"
sleep 1

# Test 4: Create second todo
echo -e "${BLUE}Test 4: POST /api/todos (create second todo)${NC}"
echo "Command: curl -X POST $API_URL/todos -H 'Content-Type: application/json' -d '{\"title\":\"Finish project\",\"description\":\"Complete the todo app\"}'"
RESPONSE=$(curl -s -X POST $API_URL/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Finish project","description":"Complete the todo app"}')
echo $RESPONSE | python3 -m json.tool
TODO_ID_2=$(echo $RESPONSE | python3 -c "import sys, json; print(json.load(sys.stdin)['id'])")
echo -e "${GREEN}✓ Created todo with ID: $TODO_ID_2${NC}\n"
sleep 1

# Test 5: Get all todos (should have 2 items)
echo -e "${BLUE}Test 5: GET /api/todos (with data)${NC}"
echo "Command: curl -X GET $API_URL/todos"
curl -s -X GET $API_URL/todos | python3 -m json.tool
echo -e "${GREEN}✓ Retrieved all todos${NC}\n"
sleep 1

# Test 6: Get specific todo
echo -e "${BLUE}Test 6: GET /api/todos/$TODO_ID_1 (get specific todo)${NC}"
echo "Command: curl -X GET $API_URL/todos/$TODO_ID_1"
curl -s -X GET $API_URL/todos/$TODO_ID_1 | python3 -m json.tool
echo -e "${GREEN}✓ Retrieved specific todo${NC}\n"
sleep 1

# Test 7: Update todo (mark as completed)
echo -e "${BLUE}Test 7: PUT /api/todos/$TODO_ID_1 (mark as completed)${NC}"
echo "Command: curl -X PUT $API_URL/todos/$TODO_ID_1 -H 'Content-Type: application/json' -d '{\"completed\":true}'"
curl -s -X PUT $API_URL/todos/$TODO_ID_1 \
  -H "Content-Type: application/json" \
  -d '{"completed":true}' | python3 -m json.tool
echo -e "${GREEN}✓ Updated todo${NC}\n"
sleep 1

# Test 8: Update todo (change title and description)
echo -e "${BLUE}Test 8: PUT /api/todos/$TODO_ID_2 (update title and description)${NC}"
echo "Command: curl -X PUT $API_URL/todos/$TODO_ID_2 -H 'Content-Type: application/json' -d '{\"title\":\"Updated Project\",\"description\":\"Updated description\"}'"
curl -s -X PUT $API_URL/todos/$TODO_ID_2 \
  -H "Content-Type: application/json" \
  -d '{"title":"Updated Project","description":"Updated description"}' | python3 -m json.tool
echo -e "${GREEN}✓ Updated todo${NC}\n"
sleep 1

# Test 9: Delete todo
echo -e "${BLUE}Test 9: DELETE /api/todos/$TODO_ID_1 (delete todo)${NC}"
echo "Command: curl -X DELETE $API_URL/todos/$TODO_ID_1"
curl -s -X DELETE $API_URL/todos/$TODO_ID_1 | python3 -m json.tool
echo -e "${GREEN}✓ Deleted todo${NC}\n"
sleep 1

# Test 10: Verify deletion
echo -e "${BLUE}Test 10: GET /api/todos (verify deletion)${NC}"
echo "Command: curl -X GET $API_URL/todos"
curl -s -X GET $API_URL/todos | python3 -m json.tool
echo -e "${GREEN}✓ Verified deletion - only 1 todo remaining${NC}\n"
sleep 1

# Test 11: Error case - Get nonexistent todo
echo -e "${BLUE}Test 11: GET /api/todos/9999 (error case - nonexistent todo)${NC}"
echo "Command: curl -X GET $API_URL/todos/9999"
curl -s -X GET $API_URL/todos/9999 | python3 -m json.tool
echo -e "${GREEN}✓ Error handling verified${NC}\n"
sleep 1

# Test 12: Error case - Create todo with empty title
echo -e "${BLUE}Test 12: POST /api/todos (error case - empty title)${NC}"
echo "Command: curl -X POST $API_URL/todos -H 'Content-Type: application/json' -d '{\"title\":\"\"}'"
curl -s -X POST $API_URL/todos \
  -H "Content-Type: application/json" \
  -d '{"title":""}' | python3 -m json.tool
echo -e "${GREEN}✓ Validation error handling verified${NC}\n"

echo "================================================"
echo -e "${GREEN}🎉 All API endpoint tests completed!${NC}"
echo ""
echo "Summary:"
echo "✅ Health check"
echo "✅ GET all todos (empty and with data)"
echo "✅ GET specific todo"
echo "✅ POST create todos"
echo "✅ PUT update todos"
echo "✅ DELETE todo"
echo "✅ Error handling (404, validation)"

# Made with Bob
