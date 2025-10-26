# MCP-Tutorials
A comprehensive guide on Model Context Protocol (MCP) with FastMCP and PydanticAI

Can find my blog *"Comprehensive Guide on MCP with FastMCP and PydanticAI: Beginner to Advance"* from szeyu.medium.com

---

## Introduction

* **What is MCP?** Model Context Protocol allows applications to provide context for LLMs in a standardized way
* **Why MCP matters:** Separates context provision from LLM interaction, enabling secure, standardized data access
* **What this guide covers:** From PydanticAI setup with Gemini to advanced MCP server implementations, authentication, and real-world applications
* **Target audience:** Developers wanting to build context-aware AI tools and agents with practical LLM demonstrations

**Key Learning Approach:** Each MCP concept is immediately demonstrated with a working PydanticAI client, so you can see how LLMs actually use MCP tools and resources in real scenarios.

---

## Chapter 1: Getting Started with MCP

### Theory
* **What is MCP?** Brief overview of Model Context Protocol
* **Why MCP matters:** Standardized way for LLMs to access tools and data
* **FastMCP:** High-level framework for rapid MCP server development

### Notebook Sections
1. **Installation:** `uv add "mcp[cli]"` - Get MCP development tools
2. **Hello World Server:** Create a simple calculator MCP server in 10 lines
3. **Test Your Server:** Use `uv run mcp dev server.py` to see it work
4. **What Just Happened?** Understanding the server-client interaction

---

## Chapter 2: PydanticAI Setup with MCP

### Theory
* **PydanticAI Overview:** Modern Python framework for AI applications
* **Gemini Integration:** Google's efficient model for MCP demonstrations
* **MCP Client Role:** How PydanticAI connects to MCP servers

### Notebook Sections
1. **Installation:** `uv add "pydantic-ai-slim[google]"` and API setup
2. **Basic Agent:** Create a simple Gemini agent (no MCP yet)
3. **Connect to MCP:** Link your agent to the calculator server from Chapter 1
4. **Live Demo:** Watch Gemini solve math problems using your MCP tools
5. **Understanding the Flow:** See how AI agents use MCP in practice

---

## Chapter 3: Understanding MCP Building Blocks

### Theory
* **Resources:** Data exposure (like GET endpoints) - files, APIs, databases
* **Tools:** Function execution (like POST endpoints) - computations, side effects
* **Prompts:** Reusable LLM interaction templates
* **Important:** AI agents can ONLY use Tools, not Resources directly

### Notebook Sections
1. **Resources in Action:**
   - Simple resources (`text://`, `config://`, `info://`)
   - File system resources (`file://documents/{name}`)
   - Directory listing resources (`dir://{dirpath}`)
   
2. **Tools for AI Agents:**
   - Simple tools placeholders
     - calculator server
     - get weather server
   
3. **Resource vs Tool Comparison:**
   - Side-by-side examples showing both versions
   - Clear explanation of why agents need tools, not resources
   - Multiple server examples (filesys, git_status, network_info, system_status)
   
4. **Prompts for Guidance:**
   - Code review prompts
   - Debug assistant prompts
   - Documentation generation prompts

---

## Chapter 4: Structured Data and Type Safety

### Theory
* **Structured Output:** Type-safe data validation and serialization
* **Pydantic Models:** Data validation and error handling
* **Type Safety:** Ensuring reliable data exchange between Gemini and MCP servers

### Notebook Sections
1. **Pydantic Models:**
   - Weather data structures
   - User profile models
   - **PydanticAI Demo:** Type-safe data exchange with Gemini
2. **Validation and Errors:**
   - Input validation
   - Error handling patterns
   - **PydanticAI Demo:** Robust error handling in Gemini interactions
3. **Advanced Types:**
   - TypedDict examples
   - Custom validators
   - **PydanticAI Demo:** Complex data structures with Gemini

---

## Chapter 5: Context and Session Management

### Theory
* **Context Object:** Access to MCP capabilities (logging, progress, resource reading)
* **Session Management:** Client-server communication lifecycle
* **Progress Reporting:** Real-time operation updates

### Notebook Sections
1. **Context Usage:**
   - Logging at different levels (debug, info, warning, error)
   - Progress reporting for long-running tasks
   - **PydanticAI Demo:** Observing context usage in real-time with Gemini
2. **Lifespan Management:**
   - Database connection setup/cleanup
   - Shared resource initialization
   - **PydanticAI Demo:** Server lifecycle with persistent Gemini sessions
3. **Session Properties:**
   - Client parameter access
   - Notification sending
   - **PydanticAI Demo:** Multi-turn conversations with MCP context

---

## Chapter 6: Advanced Tool Features

### Theory
* **Elicitation:** Requesting additional user input with validation
* **Sampling:** LLM text generation within tools
* **Images:** Handling image data with PIL integration

### Notebook Sections
1. **Elicitation Example:**
   - Restaurant booking with alternative date selection
   - Form validation and user interaction
   - **PydanticAI Demo:** Gemini handling elicitation requests
2. **Sampling Example:**
   - Poem generation using LLM sampling
   - Message creation and content handling
   - **PydanticAI Demo:** Gemini generating content through MCP sampling
3. **Image Processing:**
   - Thumbnail creation with PIL
   - Image data serialization
   - **PydanticAI Demo:** Gemini processing images through MCP tools

---

## Chapter 7: Transport Options and Deployment

### Theory
* **stdio Transport:** Direct process communication (great for development)
* **Streamable HTTP:** Modern transport with stateful/stateless modes (recommended for PydanticAI)
* **ASGI Integration:** Mounting MCP servers in existing applications

### Notebook Sections
1. **Streamable HTTP Setup:**
   - Stateful vs stateless servers
   - JSON vs SSE response formats
   - **PydanticAI Demo:** Gemini connecting via Streamable HTTP transport
2. **ASGI Integration:**
   - Starlette mounting examples
   - Multiple server deployment
   - **PydanticAI Demo:** Production-ready Gemini deployments
3. **Development vs Production:**
   - Development mode with MCP Inspector
   - Production deployment considerations
   - **PydanticAI Demo:** Scaling Gemini with multiple MCP servers

---

## Chapter 8: Authentication and Security

### Theory
* **OAuth 2.1 Resource Server:** MCP servers as protected resource providers
* **Token Verification:** Implementing custom token validators
* **Client Authentication:** OAuth flows for MCP clients

### Notebook Sections
1. **Resource Server Setup:**
   - Token verifier implementation
   - Auth settings configuration
   - Protected tool examples
   - **PydanticAI Demo:** Gemini accessing authenticated MCP servers
2. **Client Authentication:**
   - OAuth client provider setup
   - Token storage implementation
   - **PydanticAI Demo:** Secure Gemini interactions with protected resources
3. **Security Best Practices:**
   - Token validation
   - Scope enforcement
   - **PydanticAI Demo:** Error handling and security in production scenarios

---

## Chapter 9: Low-Level Server Implementation

### Theory
* **Full Protocol Control:** Custom message handling
* **Lifecycle Management:** Startup/shutdown with resource management
* **Advanced Capabilities:** Custom notification options

### Notebook Sections
1. **Low-Level Server Setup:**
   - Server initialization with lifespan
   - Tool and prompt handlers
   - Resource management
   - **PydanticAI Demo:** Custom server with embedded Gemini for specialized tasks
2. **Advanced Features:**
   - Custom notification handling
   - Structured output with validation
   - Error handling and logging
   - **PydanticAI Demo:** Advanced Gemini integration with custom protocols
3. **Performance Considerations:**
   - Resource pooling
   - Async operation optimization
   - **PydanticAI Demo:** Optimizing Gemini performance in MCP servers

---

## Chapter 10: Building Custom MCP Clients

### Theory
* **Client Architecture:** Session management and transport abstraction
* **Display Utilities:** Human-readable names and metadata
* **Result Parsing:** Handling different content types

### Notebook Sections
1. **Basic Client:**
   - stdio client implementation
   - Session initialization
   - Tool calling and resource reading
   - **PydanticAI Demo:** Building custom Gemini clients for specific MCP servers
2. **Advanced Client Features:**
   - Display name utilities
   - Structured content parsing
   - Error handling and recovery
   - **PydanticAI Demo:** Robust Gemini clients with advanced error handling
3. **Streamable HTTP Client:**
   - HTTP transport setup
   - Session management
   - Authentication integration
   - **PydanticAI Demo:** Production Gemini clients with authentication

---

## Chapter 11: Real-World Applications

### Theory
* **AI Assistant Integration:** Using MCP for context-aware AI tools
* **Workflow Automation:** Combining multiple MCP servers
* **Data Pipeline:** Streaming and batch processing

### Notebook Sections
1. **AI Assistant Project:**
   - Document search and retrieval
   - Knowledge base integration
   - Context-aware responses
   - **PydanticAI Demo:** Complete Gemini-powered assistant with MCP integration
2. **Workflow Example:**
   - File processing pipeline
   - API integration
   - Database operations
   - **PydanticAI Demo:** Gemini orchestrating complex workflows via MCP
3. **Production Considerations:**
   - Monitoring and logging
   - Error handling
   - Performance optimization
   - **PydanticAI Demo:** Production-ready Gemini applications with MCP

---

## Chapter 12: Best Practices and Production Deployment

### Theory
* **Code Organization:** Modular server design
* **Error Handling:** Graceful failure management
* **Performance:** Caching, batching, optimization
* **Monitoring:** Logging, metrics, debugging

### Notebook Sections
1. **Code Organization:**
   - Modular server architecture
   - Configuration management
   - Testing strategies
   - **PydanticAI Demo:** Best practices for organizing Gemini + MCP projects
2. **Production Deployment:**
   - Environment configuration
   - Security hardening
   - Monitoring setup
   - **PydanticAI Demo:** Deploying Gemini applications with MCP in production
3. **Troubleshooting:**
   - Common issues and solutions
   - Debugging techniques
   - Performance profiling
   - **PydanticAI Demo:** Debugging Gemini-MCP integration issues

---

## Conclusion and Next Steps

* **Key Learnings Recap:** Core MCP concepts, PydanticAI integration, practical applications, best practices
* **Hands-on Practice:** Encouraging experimentation with provided notebooks and Gemini demonstrations
* **Resources:** Links to official documentation, examples, and community
* **Contribution:** Ways to contribute to the MCP ecosystem and PydanticAI integration

---

## Tutorial Structure Guidelines

* **Hands-First Approach:** Start with working examples, then explain the theory
* **Progressive Complexity:** Each chapter builds on the previous one with manageable increments
* **Consistent Format:** Theory → Practical Implementation → PydanticAI Demo → Hands-on Exercises
* **Live Demonstrations:** Every MCP concept is immediately demonstrated with working Gemini interactions
* **Practical Focus:** Real-world examples with live LLM demonstrations throughout
* **Interactive Elements:** "Try This" challenges and experimentation prompts with Gemini
* **Visual Aids:** Architecture diagrams and flow charts showing MCP-Gemini interactions