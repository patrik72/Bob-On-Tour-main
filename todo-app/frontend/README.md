# Todo App Frontend

A modern, responsive frontend for the Todo application built with vanilla HTML, CSS, and JavaScript.

## Features

- ✨ Clean and modern UI design
- 📱 Fully responsive (mobile, tablet, desktop)
- 🎨 Beautiful gradient theme with smooth animations
- 📊 Real-time statistics (total, completed, pending tasks)
- 🔍 Filter tasks by status (all, active, completed)
- ✅ Toggle task completion
- 🗑️ Delete tasks with confirmation
- 🔔 Toast notifications for user feedback
- 🎯 Empty state when no tasks exist
- ⚡ Fast and lightweight (no frameworks)

## File Structure

```
frontend/
├── index.html      # Main HTML structure
├── styles.css      # Responsive CSS styling
├── app.js          # JavaScript for API interactions
└── README.md       # This file
```

## Getting Started

### Prerequisites

- The backend server must be running on `http://localhost:5001`
- A modern web browser (Chrome, Firefox, Safari, Edge)

### Running the Frontend

1. **Start the Backend Server** (if not already running):
   ```bash
   cd ../backend
   python app.py
   ```

2. **Open the Frontend**:
   - Simply open `index.html` in your web browser
   - Or use a local server (recommended):
     ```bash
     # Using Python
     python -m http.server 8000
     
     # Using Node.js (if you have http-server installed)
     npx http-server -p 8000
     ```
   - Then navigate to `http://localhost:8000`

## Usage

### Adding a Task

1. Enter a task title in the input field (required)
2. Optionally add a description in the textarea
3. Click "Add Task" or press Enter

### Managing Tasks

- **Complete a task**: Click the checkbox next to the task
- **Delete a task**: Click the "Delete" button (confirmation required)
- **Filter tasks**: Use the filter buttons (All, Active, Completed)

### Statistics

The stats section shows:
- **Total Tasks**: All tasks in the system
- **Completed**: Tasks marked as done
- **Pending**: Tasks still active

## API Integration

The frontend communicates with the backend API at `http://localhost:5001/api`:

- `GET /api/todos` - Fetch all todos
- `POST /api/todos` - Create a new todo
- `PUT /api/todos/:id` - Update a todo
- `DELETE /api/todos/:id` - Delete a todo

## Design Features

### Color Scheme
- Primary: Indigo (#6366f1)
- Success: Green (#10b981)
- Danger: Red (#ef4444)
- Background: White with gradient header

### Responsive Breakpoints
- Desktop: > 768px
- Tablet: 481px - 768px
- Mobile: ≤ 480px

### Animations
- Smooth transitions on hover
- Slide-in animation for new tasks
- Toast notifications with slide-up effect
- Loading spinner for async operations

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Error Handling

The app handles various error scenarios:
- Backend server not running
- Network errors
- Invalid input validation
- Failed API requests

All errors are displayed with user-friendly messages via toast notifications or error banners.

## Customization

### Changing the API URL

Edit the `API_BASE_URL` constant in `app.js`:

```javascript
const API_BASE_URL = 'http://your-backend-url:port/api';
```

### Modifying Colors

Edit the CSS variables in `styles.css`:

```css
:root {
    --primary-color: #6366f1;
    --success-color: #10b981;
    --danger-color: #ef4444;
    /* ... other variables */
}
```

## Performance

- No external dependencies
- Minimal JavaScript bundle
- Optimized CSS with modern features
- Efficient DOM manipulation
- Lazy loading of todos

## Accessibility

- Semantic HTML structure
- Proper ARIA labels
- Keyboard navigation support
- Focus indicators
- Color contrast compliance

## Future Enhancements

Potential features to add:
- Edit task functionality
- Drag and drop reordering
- Due dates and priorities
- Search functionality
- Dark mode toggle
- Local storage backup
- Offline support with Service Workers

## Troubleshooting

### Tasks not loading
- Ensure backend server is running on port 5001
- Check browser console for errors
- Verify CORS is enabled on backend

### Styling issues
- Clear browser cache
- Ensure styles.css is properly linked
- Check for CSS conflicts

### JavaScript errors
- Check browser console
- Ensure app.js is properly linked
- Verify API_BASE_URL is correct

## License

This project is part of the Bob-On-Tour workshop.

---

Made with ❤️ using vanilla JavaScript