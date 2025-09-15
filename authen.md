 File Structure & Responsibilities:

  1. product/main.py - Entry point, includes all routers
  2. product/routers/login.py - Core JWT authentication logic
  3. product/routers/seller.py - User registration with password hashing
  4. product/routers/product.py - Protected endpoints using JWT
  5. product/models.py - Database models (Seller, Product)
  6. product/schemas.py - Pydantic models for validation
  7. product/database.py - Database connection and session management

  Authentication Flow (Step-by-Step Execution Order):

  Step 1: User Registration (product/routers/seller.py:15-24)

  - Endpoint: POST /seller
  - Process:
    a. Receive user credentials (username, email, password)
    b. Hash password using bcrypt via pwd_context.hash()
    c. Store hashed credentials in SQLite database (product.db)

  Step 2: User Login (product/routers/login.py:29-44)

  - Endpoint: POST /login
  - Process:
    a. Receive login credentials via OAuth2PasswordRequestForm
    b. Query database for user by username
    c. Verify password using pwd_context.verify() against stored hash
    d. If valid, generate JWT token using generate_token()
    e. Return access token and token type

  Step 3: JWT Token Generation (product/routers/login.py:22-27)

  - Function: generate_token()
  - Process:
    a. Create payload with user data ({"sub": username})
    b. Add expiration time (20 minutes from now)
    c. Encode JWT using SECRET_KEY and HS256 algorithm
    d. Return signed JWT token

  Step 4: Protected Route Access (product/routers/product.py:26-29)

  - Example: GET / (requires authentication)
  - Process:
    a. Client sends request with Authorization: Bearer <token> header
    b. oauth2_scheme extracts token from header
    c. get_current_user() dependency validates token
    d. If valid, proceed to endpoint logic
    e. Return protected data

  Step 5: Token Validation (product/routers/login.py:46-62)

  - Function: get_current_user()
  - Process:
    a. Extract token from Authorization header
    b. Decode JWT using same SECRET_KEY and algorithm
    c. Extract username from token payload (sub claim)
    d. Validate expiration and structure
    e. Return user info or raise authentication exception

  Key Configuration (product/routers/login.py:11-19):

  - SECRET_KEY: "b5f49c1f5d9dc933b8de49ba3de4b1c7ff20e4e92f221063dfd74cd8cb2b8aa0"
  - Algorithm: HS256
  - Token Expiration: 20 minutes
  - OAuth2 Token URL: /login

  Security Features Implemented:

  1. Password Hashing: bcrypt with salt
  2. JWT Expiration: 20-minute timeout
  3. Token Validation: Signature verification
  4. Dependency Injection: Clean separation of concerns
  5. Exception Handling: Proper HTTP status codes

  Flow Example:

  1. Register: POST /seller → Hash password → Store in DB
  2. Login: POST /login → Verify credentials → Generate JWT → Return token
  3. Access Protected Route: GET / with Authorization: Bearer <token> → Validate token →
  Return data