# Kuldip Patel Portfolio - Backend Integration Contracts

## Overview
This document outlines the API contracts and integration plan for connecting the frontend portfolio to the backend services.

---

## 1. Contact Form Submission

### Current State (Mocked)
- Location: `/app/frontend/src/components/Contact.jsx`
- Mock behavior: setTimeout with success message after 1.5s
- Form data: `{ name, email, message }`

### Backend Implementation Plan

**Endpoint:** `POST /api/contact`

**Request Body:**
```json
{
  "name": "string (required, max 100 chars)",
  "email": "string (required, valid email)",
  "message": "string (required, max 2000 chars)"
}
```

**Response (Success - 200):**
```json
{
  "success": true,
  "message": "Thank you for reaching out! I'll get back to you soon.",
  "submission_id": "uuid"
}
```

**Response (Error - 400):**
```json
{
  "success": false,
  "message": "Validation error message"
}
```

**MongoDB Collection:** `contact_submissions`
**Schema:**
```javascript
{
  _id: ObjectId,
  name: String,
  email: String,
  message: String,
  submitted_at: DateTime,
  read: Boolean (default: false),
  ip_address: String (optional)
}
```

### Frontend Changes Required
1. Replace mock setTimeout in `Contact.jsx` with actual API call to `${API}/contact`
2. Use axios for POST request
3. Handle loading, success, and error states
4. Display appropriate messages from API response

---

## 2. Portfolio Data (Future Enhancement - Optional)

### Current State (Mocked)
- Location: `/app/frontend/src/data/mockData.js`
- All data is hardcoded in mock file

### Potential Backend Endpoints (If dynamic data needed)

**Endpoint:** `GET /api/profile`
- Returns personalInfo object

**Endpoint:** `GET /api/experience`
- Returns experiences array

**Endpoint:** `GET /api/skills`
- Returns skills array

**Endpoint:** `GET /api/certifications`
- Returns certifications array

### Decision: Keep as static data in mockData.js for now
- Personal portfolio data rarely changes
- No need for dynamic loading overhead
- Can be converted to backend later if needed

---

## 3. Analytics (Future Enhancement - Optional)

### Potential Endpoint
**Endpoint:** `POST /api/analytics/page-view`
- Track page views and user interactions
- Non-blocking, fire-and-forget

---

## Integration Steps

### Phase 1: Contact Form Backend
1. Create FastAPI endpoint `/api/contact` in `backend/server.py`
2. Add Pydantic model for request validation
3. Implement MongoDB insertion logic
4. Add email validation
5. Test with curl/Postman
6. Update frontend to use real API
7. Remove mock setTimeout from Contact.jsx

### Phase 2: Testing
1. Test form submission with valid data
2. Test form submission with invalid data (empty fields, invalid email)
3. Test error handling
4. Verify MongoDB storage
5. Test user experience (loading states, success/error messages)

### Phase 3: Polish
1. Add rate limiting (prevent spam)
2. Add CAPTCHA if needed (future)
3. Add admin panel to view submissions (future)

---

## Environment Variables

**Frontend (.env):**
- `REACT_APP_BACKEND_URL` - Already configured ✓

**Backend (.env):**
- `MONGO_URL` - Already configured ✓
- `DB_NAME` - Already configured ✓

---

## Notes
- Contact form is the ONLY backend integration needed for MVP
- All other data remains static in mockData.js
- Email notification is mocked (no external email service integration per user request)
- Form submissions stored in MongoDB for later review
