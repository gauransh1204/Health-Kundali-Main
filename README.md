# Health Kundali - Frontend

A React-based frontend for the Medical Hub application with modern UI components and responsive design.

## 🚀 Quick Start

### Prerequisites
- Node.js 16+ 
- npm or yarn
- Backend API running on `http://localhost:8000`

### 1. Installation

1. **Navigate to Frontend Directory**
   ```bash
   cd FRONTEND
   ```

2. **Install Dependencies**
   ```bash
   npm install
   ```

3. **Start Development Server**
   ```bash
   npm start
   ```

The application will open at `http://localhost:3000`

## 🎨 Features

### User Features
- **Health ID Registration**: Create unique health IDs for patients
- **User Profile Management**: Complete profile with medical information
- **Medical History**: View personal medical records
- **Contact Support**: Submit queries and feedback

### Hospital Features
- **Hospital Dashboard**: Manage patient records and visits
- **Patient Search**: Find patients by health ID
- **Patient Entry**: Record new patient visits and medical history
- **Medical Reports**: Upload and manage patient reports

### UI/UX Features
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Modern UI**: Clean and intuitive interface
- **Tailwind CSS**: Utility-first CSS framework
- **React Router**: Client-side routing
- **Bootstrap Components**: Pre-built UI components

## 🛠️ Available Scripts

### Development
```bash
# Start development server
npm start

# Run tests
npm test

# Build for production
npm run build
```

### Production Build
```bash
# Create optimized production build
npm run build

# Serve production build locally
npx serve -s build
```

## 📁 Project Structure

```
FRONTEND/
├── public/
│   ├── index.html
│   ├── favicon.ico
│   └── manifest.json
├── src/
│   ├── components/
│   │   ├── Hospital/
│   │   │   ├── Dashboard.js
│   │   │   ├── Hospital_login.js
│   │   │   ├── Hospital_Navbar.js
│   │   │   ├── PatientEntry.js
│   │   │   └── SearchUser.js
│   │   ├── User/
│   │   │   ├── User_Navbar.js
│   │   │   └── UserProfile.js
│   │   ├── About.js
│   │   ├── Contact.js
│   │   ├── Footer.js
│   │   ├── GetID.js
│   │   ├── Home.js
│   │   ├── Login.js
│   │   ├── Navbar.js
│   │   └── Signup.js
│   ├── images/
│   │   └── [medical images]
│   ├── styles/
│   │   └── animation.css
│   ├── App.js
│   ├── App.css
│   ├── index.js
│   └── index.css
├── package.json
├── tailwind.config.js
└── README.md
```

## 🎯 Key Components

### User Components
- **Home**: Landing page with features overview
- **GetID**: Health ID registration form
- **Login**: User authentication
- **UserProfile**: Personal profile management
- **Contact**: Support and feedback form

### Hospital Components
- **Hospital_login**: Hospital authentication
- **Dashboard**: Hospital management interface
- **SearchUser**: Patient search functionality
- **PatientEntry**: Medical record entry form

### Shared Components
- **Navbar**: Main navigation
- **Footer**: Site footer
- **About**: About page

## 🔧 Configuration

### API Configuration
The frontend is configured to connect to the backend API at `http://localhost:8000`. To change this:

1. Update API calls in components
2. Modify axios base URL if needed
3. Ensure CORS is properly configured in backend

### Styling
- **Tailwind CSS**: Utility-first CSS framework
- **Bootstrap**: Component library
- **Custom CSS**: Additional styling in `App.css` and `index.css`

### Environment Variables
Create a `.env` file in the frontend directory if needed:
```env
REACT_APP_API_URL=http://localhost:8000
REACT_APP_ENV=development
```

## 🚀 Deployment

### Build for Production
```bash
npm run build
```

This creates a `build` folder with optimized production files.

### Deploy to Static Hosting
The build folder can be deployed to:
- **Netlify**: Drag and drop the build folder
- **Vercel**: Connect your GitHub repository
- **GitHub Pages**: Use `gh-pages` package
- **AWS S3**: Upload build folder to S3 bucket

### Deploy to Vercel
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel

# Or connect GitHub repository in Vercel dashboard
```

## 🔍 Troubleshooting

### Common Issues

1. **API Connection Error**
   - Ensure backend is running on `http://localhost:8000`
   - Check CORS configuration in backend
   - Verify API endpoints are correct

2. **Build Errors**
   - Clear node_modules and reinstall: `rm -rf node_modules && npm install`
   - Check for syntax errors in components
   - Ensure all imports are correct

3. **Styling Issues**
   - Verify Tailwind CSS is properly configured
   - Check if Bootstrap classes are working
   - Ensure CSS files are imported correctly

4. **Routing Issues**
   - Check if all routes are defined in App.js
   - Verify React Router is properly installed
   - Ensure components are exported correctly

### Development Tips

1. **Hot Reload**: Changes are automatically reflected in the browser
2. **Console Errors**: Check browser console for JavaScript errors
3. **Network Tab**: Monitor API calls in browser dev tools
4. **Component State**: Use React DevTools for debugging state

## 📱 Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## 🛡️ Security Notes

- API calls include CSRF token handling
- Sensitive data is not stored in localStorage
- Authentication tokens are managed securely
- File uploads are validated on both client and server

## 📞 Support

For issues or questions:
- Check browser console for errors
- Verify backend API is running
- Ensure all dependencies are installed
- Review component imports and exports