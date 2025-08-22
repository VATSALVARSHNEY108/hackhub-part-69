import json
import os
import random
import re
from gemini_assistant import gemini_assistant


# Removed OpenAI integration - using only Gemini and local fallback

# Comprehensive AI assistant with OpenAI integration
class EnhancedAIAssistant:
    def __init__(self):
        # Enhanced team formation tips
        self.team_tips = [
            "Look for teammates with complementary skills - if you're a developer, find a designer and a business person.",
            "Diverse experience levels work great together - senior members can mentor juniors while bringing fresh perspectives.",
            "Good communication is more important than perfect technical skills. Choose people you can work with.",
            "Aim for 3-4 people per team - small enough to move fast, large enough to handle different aspects.",
            "Consider timezone compatibility if working remotely during the hackathon.",
            "Test your team's chemistry with a quick brainstorming session before committing.",
            "Establish clear roles and responsibilities early to avoid confusion during crunch time.",
            "Choose teammates who are passionate about the problem you want to solve, not just the technology.",
            "Look for people who stay calm under pressure and can adapt when plans change."
        ]

        # Expanded project ideas by category
        self.project_ideas = {
            "ai_ml": [
                "AI-powered study buddy that adapts to learning styles and generates personalized quizzes",
                "Computer vision app for real-time sign language translation",
                "Machine learning model to predict and prevent equipment failures in smart buildings",
                "AI chatbot for mental health support with mood tracking and therapy techniques",
                "Automated code review assistant that suggests improvements and catches bugs"
            ],
            "web_mobile": [
                "Social platform for skill sharing and local community building",
                "Progressive web app for offline-first note-taking with smart organization",
                "Mobile app for crowdsourced accessibility mapping of public spaces",
                "Real-time collaboration tool for remote teams with integrated video and whiteboarding",
                "Gamified habit tracker that creates social accountability groups"
            ],
            "iot_hardware": [
                "Smart home energy optimizer using IoT sensors and machine learning",
                "Wearable device for monitoring air quality and providing health alerts",
                "IoT-based smart garden system with automated watering and growth tracking",
                "Connected pet monitoring system with health analytics and vet recommendations",
                "Smart parking solution using sensors and mobile payments"
            ],
            "social_impact": [
                "Platform connecting volunteers with local nonprofits based on skills and availability",
                "App for reporting and tracking community infrastructure issues",
                "Digital literacy training platform for seniors with simplified interfaces",
                "Food waste reduction app connecting restaurants with food banks",
                "Emergency preparedness app with community alert system and resource sharing"
            ],
            "fintech": [
                "Micro-investment app that rounds up purchases and invests spare change",
                "Peer-to-peer lending platform for students with income-based repayment",
                "Personal finance assistant that analyzes spending patterns and suggests optimizations",
                "Cryptocurrency portfolio tracker with risk assessment and educational content",
                "Digital wallet for small businesses with integrated accounting and tax preparation"
            ],
            "health_wellness": [
                "Mental health check-in app with mood tracking and personalized coping strategies",
                "Fitness app that creates custom workouts based on available equipment and time",
                "Medication reminder system with pill identification and interaction warnings",
                "Sleep optimization app that analyzes patterns and suggests environmental improvements",
                "Nutrition tracker that scans food labels and provides personalized dietary advice"
            ]
        }

        # Comprehensive role-based advice
        self.role_advice = {
            "developer": "You bring technical implementation skills. Look for designers for UI/UX and business minds for strategy. Focus on feasible MVPs and clean, scalable code.",
            "designer": "Your visual and user experience skills are crucial. Partner with developers and product thinkers. Create wireframes early and test usability assumptions.",
            "business": "Your strategic thinking is valuable. Team up with technical implementers and creative designers. Focus on market validation and compelling storytelling.",
            "data": "Your analytical skills are in high demand. Join forces with developers and domain experts. Prepare datasets early and focus on actionable insights.",
            "product": "You bridge technical and business needs. Work with all team members to define scope and priorities. Keep the user experience at the center of decisions.",
            "marketing": "Your growth and communication skills are essential for demos. Partner with technical team members and focus on user acquisition strategies.",
            "researcher": "Your deep domain knowledge adds credibility. Collaborate with implementers to translate research into practical solutions."
        }

        # Hackathon timeline and planning advice
        self.timeline_advice = {
            "planning": [
                "Spend the first 2-3 hours on ideation and team formation - don't rush this step",
                "Create a project timeline with hourly milestones for the first day",
                "Set up your development environment and version control immediately",
                "Define your MVP clearly and write it down - refer back to it when you get distracted"
            ],
            "development": [
                "Start with the core functionality first, then add features if time permits",
                "Use existing libraries and frameworks to save time - don't reinvent the wheel",
                "Make frequent commits and push to version control regularly",
                "Test your app on different devices and browsers early and often"
            ],
            "presentation": [
                "Start preparing your pitch at least 4 hours before the deadline",
                "Practice your demo multiple times and have a backup plan if tech fails",
                "Tell a story: problem, solution, impact - not just technical features",
                "Prepare for questions about scalability, monetization, and technical challenges"
            ]
        }

        # Technical tips and best practices
        self.technical_tips = {
            "architecture": [
                "Choose technologies your team knows well - hackathons aren't the time to learn new frameworks",
                "Use cloud platforms for quick deployment - Vercel, Netlify, Heroku make hosting easy",
                "Set up CI/CD early if you have the expertise - automated testing saves debugging time",
                "Design your database schema on paper before coding to avoid restructuring later"
            ],
            "apis": [
                "Research API rate limits and authentication requirements before building dependencies",
                "Always have a fallback plan if external APIs fail during the demo",
                "Use API mocking tools for development when external services are unreliable",
                "Document your API endpoints clearly for team members working on frontend"
            ],
            "frontend": [
                "Use CSS frameworks like Bootstrap or Tailwind for rapid UI development",
                "Focus on core user flows first - you can always improve visual polish later",
                "Make sure your app works on mobile devices, even if it's not mobile-first",
                "Use placeholder content initially, then replace with real data when backend is ready"
            ],
            "data": [
                "Clean and validate your datasets early in the process",
                "Use visualization libraries to make your data insights compelling",
                "Prepare example queries and results to demonstrate your data analysis",
                "Consider data privacy and security implications, especially for sensitive information"
            ]
        }

        # Common hackathon pitfalls and how to avoid them
        self.pitfall_advice = [
            "Scope creep: Start small and add features only if you finish early",
            "Technical debt: Write clean code from the start - you won't have time to refactor later",
            "Poor time management: Use timeboxing and set hard deadlines for each feature",
            "Neglecting the demo: Your presentation is as important as your code",
            "Not testing early: Test on different devices and edge cases throughout development",
            "Forgetting about users: Always think about who will use your app and why",
            "Overengineering: Simple solutions that work are better than complex ones that don't",
            "Poor team communication: Use tools like Slack or Discord to stay coordinated"
        ]


# Enhanced AI assistant with OpenAI integration
ai_assistant = EnhancedAIAssistant()


# Removed OpenAI function - now using only Gemini and local fallback

def get_local_ai_suggestion(user_message, context=None):
    """
    Comprehensive local AI assistant that can handle any type of question intelligently
    """
    message_lower = user_message.lower()

    # Quick access to AI assistant data
    assistant = EnhancedAIAssistant()

    # Greeting and general conversation
    if any(word in message_lower for word in ["hello", "hi", "hey", "greetings"]):
        greetings = [
            "Hey there! Great to meet you. I'm genuinely excited to dive into whatever you're working on or thinking about. What's on your mind?",
            "Hi! I love getting to know what people are curious about or trying to solve. Whether it's something technical, creative, or just an interesting idea you want to explore, I'm all ears.",
            "Hello! There's something energizing about new conversations. I'm here to think through problems with you, brainstorm, or just have an engaging discussion about whatever interests you.",
            "Hey! I'm really curious about what brought you here today. Are you wrestling with a challenge, exploring a new idea, or just want to have an interesting conversation?"
        ]
        return random.choice(greetings)

    # Thank you responses
    elif any(phrase in message_lower for phrase in ["thank you", "thanks", "appreciate"]):
        return "That really means a lot! I love when we can work through something together and find a path forward. What else is on your mind?"

    # Creative requests and entertainment
    elif any(word in message_lower for word in ["joke", "story", "creative", "funny", "entertain"]):
        if "joke" in message_lower:
            jokes = [
                "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
                "How many programmers does it take to change a light bulb? None, that's a hardware problem!",
                "Why did the programmer quit his job? He didn't get arrays! (a raise)",
                "What's a programmer's favorite hangout place? Foo Bar!",
                "Why do Java developers wear glasses? Because they can't C#!",
                "Why don't scientists trust atoms? Because they make up everything!",
                "What did one wall say to the other wall? I'll meet you at the corner!",
                "Why did the scarecrow win an award? He was outstanding in his field!"
            ]
            return f"Oh, I love a good joke! {random.choice(jokes)} I have to admit, I find these programming puns way funnier than I probably should. Do you write code? There's something about developer humor that just hits different when you've lived through the pain yourself."
        elif "story" in message_lower:
            return """I love this story! So there was this developer who had been staring at a bug for literally hours. Nothing was working, they'd tried everything, and they were getting that special kind of frustrated that only comes from code that should absolutely be working but isn't.

Finally, in desperation, they grabbed the rubber duck sitting on their desk and started explaining the entire problem out loud, line by line. And you know what happened? Halfway through talking to this duck, they suddenly went "Oh my god, I see it!" The solution just clicked.

That's how "rubber duck debugging" became a real thing. There's something magical about forcing yourself to articulate a problem clearly enough that you could explain it to, well, a rubber duck. Your brain often finds the answer in the process of trying to teach it to someone else. Even if that someone is a bath toy."""
        else:
            return "I'm always up for some creative exploration! There's something really energizing about brainstorming wild ideas, spinning stories, or just letting our minds wander in interesting directions. What kind of creative thing are you in the mood for? We could brainstorm something innovative, dive into storytelling, or just explore whatever random creative tangent sounds fun to you."

    # Science and general knowledge
    elif any(word in message_lower for word in
             ["science", "physics", "chemistry", "biology", "math", "space", "universe", "planet"]):
        if "space" in message_lower or "universe" in message_lower:
            return """Oh, space absolutely fascinates me! The scale of everything is just mind-boggling when you really think about it. We're talking about an observable universe that's 93 billion light-years across, packed with roughly 2 trillion galaxies, each containing billions of stars. Every time I try to wrap my head around those numbers, it's like my brain just goes "nope, too big."

What really gets me excited are some of the discoveries happening right now. The James Webb telescope is showing us galaxies that formed when the universe was practically a baby, and we're finding water signatures on moons like Europa that might actually harbor life. Plus, we detected gravitational waves for the first time just a few years ago, which is like finally being able to hear the universe instead of just seeing it.

And here's something wild - about 95% of everything out there is dark matter and dark energy that we can't even directly observe. We know it's there because of how it affects everything else, but it's essentially invisible to us. It's like trying to understand a symphony when you can only hear 5% of the instruments playing.

What aspect of space gets you most curious? Are you thinking about the possibility of life elsewhere, or more about the physics of how everything works, or maybe just the sheer mind-bending scale of it all?"""
        elif "math" in message_lower:
            return """Math is everywhere once you start looking for it, and honestly, that's what makes it so fascinating to me. Like, you've got the Fibonacci sequence showing up in flower petals and seashells and spiral galaxies. It's this simple pattern - just add the two previous numbers to get the next one - but nature keeps using it over and over again.

And then there's the golden ratio, around 1.618, which architects and artists have been using for centuries because it just looks "right" to us. You can find it in the proportions of the Parthenon, in Renaissance paintings, even in the way our faces are structured. It's like there's some deep mathematical harmony that we're wired to appreciate.

What really gets me is how math that seems purely theoretical often ends up being incredibly practical. Number theory, which used to be this abstract thing mathematicians did for fun, now powers all our encryption and cybersecurity. The calculus that Newton invented to understand planetary motion now helps machine learning algorithms figure out how to recognize your face in photos.

Are you working on something mathematical, or just curious about how it all fits together? I love talking about the connections between different areas - how statistics helps us understand uncertainty, how geometry shapes our understanding of space, how algebra gives us the tools to solve problems we can't visualize directly."""
        elif "physics" in message_lower:
            return """**PHYSICS OVERVIEW:**

**Fundamental Forces:**
• **Electromagnetic** - Light, electricity, magnetism
• **Strong Nuclear** - Holds atomic nuclei together
• **Weak Nuclear** - Radioactive decay, beta radiation
• **Gravitational** - Attraction between masses

**Key Theories:**
• **Quantum Mechanics** - Behavior at atomic/subatomic scale
• **General Relativity** - Gravity as spacetime curvature
• **Thermodynamics** - Heat, energy, entropy principles
• **Classical Mechanics** - Motion, forces, momentum

**Modern Applications:**
• Lasers - Quantum physics enables precise light control
• GPS satellites - Relativistic time corrections required
• Computer chips - Quantum tunneling in transistors
• MRI machines - Nuclear magnetic resonance
• Solar panels - Photoelectric effect"""
        else:
            return """**COMPREHENSIVE SCIENCE KNOWLEDGE:**

**Life Sciences:**
• Biology - Cell structure, genetics, evolution, ecosystems
• Medicine - Human anatomy, disease mechanisms, treatments
• Ecology - Environmental interactions, climate systems

**Physical Sciences:**
• Chemistry - Atomic structure, chemical bonds, reactions
• Physics - Forces, energy, matter, universe mechanics
• Earth Science - Geology, meteorology, oceanography

**Applied Sciences:**
• Engineering - Problem-solving through scientific principles
• Technology - Innovation based on scientific discoveries
• Agriculture - Food production using biological science

**Research Methods:**
• Scientific method - Hypothesis, experimentation, analysis
• Data collection and statistical analysis
• Peer review and reproducibility standards"""

    # Geography and travel
    elif any(word in message_lower for word in ["capital", "country", "geography", "travel", "city", "culture"]):
        geography_responses = {
            "france": "Ah, France! Paris is this incredible mix of timeless elegance and modern energy. Walking through the city, you'll find yourself moving from medieval streets to grand Haussmanian boulevards to cutting-edge neighborhoods. The food culture there isn't just about restaurants - it's woven into daily life in this beautiful way.",
            "japan": "Tokyo is absolutely mind-blowing - it's like stepping into the future and the past simultaneously. You'll have these ultra-modern skyscrapers next to ancient shrines, and somehow it all works together perfectly. The attention to detail in everything from train stations to convenience stores is just incredible.",
            "germany": "Berlin has this amazing energy because of everything it's been through. You can feel the layers of history as you walk around, but it's not stuck in the past - it's become this vibrant hub of arts, tech, and culture. The city has this unique way of embracing both its complex history and its creative future.",
            "italy": "Rome is one of those places that just overwhelms you in the best way. Every corner you turn, there's something that's been standing there for literally thousands of years. But it's not a museum city - people live there, work there, have amazing meals there. It's this living connection to history.",
            "spain": "Madrid has this wonderful warmth and liveliness. Spanish culture really values taking time for relationships and enjoyment - long meals, evening strolls, late nights with friends. The art scene is incredible, and the way the city comes alive in the evenings is something special.",
            "australia": "Canberra is interesting because it's this planned capital that people often overlook, but Sydney and Melbourne are where most of the cultural action happens. Australia has this laid-back approach to life that's really appealing, plus some of the most unique wildlife and landscapes on Earth.",
            "canada": "Ottawa is beautiful, especially with those government buildings and the natural settings. But what I love about Canada is how it balances this incredible natural wilderness with really thoughtful, inclusive cities. Plus, the politeness stereotype is actually pretty accurate!",
            "brazil": "Brasília is fascinating as this modernist planned city, but the real heart of Brazilian culture is in places like Rio and São Paulo. The energy, the music, the way people connect with each other - Brazilian culture has this infectious joy and creativity."
        }

        for country, info in geography_responses.items():
            if country in message_lower:
                return f"Oh, {country}! {info}\n\nWhat draws you to thinking about {country}? Are you planning a visit, curious about the culture, or maybe working on a project related to it?"

        return """I love talking about different places and cultures! There's something fascinating about how geography shapes the way people live, eat, celebrate, and solve problems. Whether you're curious about a specific country, thinking about travel, or just interested in how different cultures approach life, I'm excited to dive into it with you. What part of the world has caught your attention?"""

    # Programming and technical questions
    elif any(word in message_lower for word in
             ["python", "javascript", "java", "html", "css", "react", "function", "code", "programming", "algorithm",
              "web", "app", "software", "debug", "error"]):
        if "fibonacci" in message_lower:
            return """Oh, Fibonacci! It's one of those classic problems that's actually really beautiful once you see what's happening. The recursive version is elegant but gets painfully slow for bigger numbers because you end up calculating the same values over and over again.

```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
```

That's the straightforward recursive approach, but for anything beyond like n=40, you'll be waiting forever. The iterative version is so much smarter:

```python
def fibonacci_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

print(fibonacci_iterative(50))  # This runs instantly!
```

What's cool is that this pattern - trading elegance for efficiency - comes up all the time in programming. Sometimes the most intuitive solution isn't the most practical one. Are you working on Fibonacci for a specific project, or just exploring algorithms?"""

        elif "sort" in message_lower or "sorting" in message_lower:
            return """Here are some common sorting algorithms in Python:

```python
# Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

# Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# Python's built-in sort (most efficient)
arr = [64, 34, 25, 12, 22, 11, 90]
arr.sort()  # In-place sorting
# or
sorted_arr = sorted(arr)  # Returns new sorted list
```"""

        elif "python" in message_lower:
            return """Python is a versatile, beginner-friendly programming language! Here are some key features:

• **Easy syntax**: Readable and intuitive code
• **Versatile**: Web development, data science, AI, automation
• **Rich ecosystem**: Millions of packages on PyPI
• **Great for beginners**: Clear syntax and excellent documentation

Popular Python frameworks:
- **Web**: Django, Flask, FastAPI
- **Data Science**: Pandas, NumPy, Matplotlib
- **AI/ML**: TensorFlow, PyTorch, scikit-learn

**Common Python use cases:**
• Web scraping with Beautiful Soup and Selenium
• API development with FastAPI or Flask
• Data analysis with Pandas and visualization with Matplotlib
• Machine learning with scikit-learn and TensorFlow
• Automation scripts for file handling and system tasks"""
        elif "javascript" in message_lower:
            return """JavaScript is the language of the web! It powers both frontend and backend development:

**Frontend**: Runs in browsers to create interactive websites
**Backend**: Node.js allows server-side JavaScript development

Key concepts:
- **Variables**: let, const, var
- **Functions**: Regular and arrow functions
- **DOM manipulation**: Changing web page content
- **Async programming**: Promises and async/await

Popular frameworks:
- **Frontend**: React, Vue, Angular
- **Backend**: Express.js, Next.js

**JavaScript is essential for modern web development** - powering interactive websites, progressive web apps, and full-stack applications with its versatile ecosystem."""
        elif "react" in message_lower:
            return """React is a popular JavaScript library for building user interfaces! Key concepts:

**Components**: Reusable pieces of UI
**JSX**: HTML-like syntax in JavaScript
**State**: Managing component data
**Props**: Passing data between components

Simple React component example:
```jsx
function Welcome({name}) {
    return <h1>Hello, {name}!</h1>;
}
```

React is great for:
- Single Page Applications (SPAs)
- Interactive user interfaces
- Mobile apps (React Native)

**React's component-based architecture** makes it ideal for building scalable, maintainable user interfaces with reusable code patterns."""
        elif any(word in message_lower for word in ["debug", "error", "bug", "fix"]):
            return """Debugging tips for any programming language:

🔍 **Read error messages carefully** - They often tell you exactly what's wrong
📍 **Check line numbers** - Start where the error points
🖨️ **Use print statements** - See what your variables contain
🔄 **Reproduce the issue** - Can you make it happen consistently?
🧠 **Rubber duck debugging** - Explain your code line by line
📚 **Check documentation** - Make sure you're using functions correctly
🔍 **Google the exact error** - Someone else probably had this issue

What specific error are you trying to fix?"""
        else:
            return """I can help with many programming topics:

**Languages**: Python, JavaScript, Java, C++, HTML/CSS
**Concepts**: Algorithms, data structures, debugging
**Web Development**: Frontend, backend, databases
**Frameworks**: React, Vue, Django, Flask
**Tools**: Git, APIs, testing

What programming topic would you like help with? Feel free to share code if you're stuck on something specific!"""

    # Business and career advice
    elif any(word in message_lower for word in
             ["business", "startup", "entrepreneur", "career", "job", "interview", "resume"]):
        if "startup" in message_lower:
            return """Starting a business? Here's some essential advice:

💡 **Validate your idea**: Talk to potential customers before building
💰 **Start lean**: Build a minimum viable product (MVP) first
📊 **Know your market**: Research competitors and target audience
💵 **Watch your finances**: Keep costs low and track every expense
🤝 **Build relationships**: Network with mentors, advisors, and customers
📈 **Focus on growth**: Measure what matters and iterate quickly

What specific aspect of starting a business interests you?"""
        elif "interview" in message_lower:
            return """Job interview tips:

🎯 **Research the company**: Know their mission, values, and recent news
💼 **Prepare your stories**: Have specific examples ready using the STAR method
❓ **Ask good questions**: Show interest in the role and company culture
👔 **Dress appropriately**: Better to be slightly overdressed
⏰ **Arrive early**: Plan your route and arrive 10-15 minutes early
🙏 **Follow up**: Send a thank-you email within 24 hours

Need help preparing for a specific type of interview?"""
        else:
            return "I can help with business advice, career guidance, interview prep, or entrepreneurship questions! What specific area interests you?"

    # Cooking and recipes
    elif any(word in message_lower for word in
             ["cook", "bake", "recipe", "food", "kitchen", "meal", "ingredients", "chef"]):
        if "cookie" in message_lower:
            return """Here's a simple chocolate chip cookie recipe:

**Ingredients:**
- 2¼ cups flour
- 1 tsp baking soda
- 1 tsp salt
- 1 cup butter (softened)
- ¾ cup brown sugar
- ¼ cup white sugar
- 2 eggs
- 2 tsp vanilla
- 2 cups chocolate chips

**Instructions:**
1. Preheat oven to 375°F (190°C)
2. Mix flour, baking soda, and salt in a bowl
3. Cream butter and sugars, add eggs and vanilla
4. Gradually mix in flour mixture
5. Stir in chocolate chips
6. Drop spoonfuls on baking sheet
7. Bake 9-11 minutes until golden brown

**Tips:** Don't overbake - cookies continue cooking on the hot pan!

Want any other baking tips?"""
        elif "cake" in message_lower or ("bake" in message_lower and "cookie" not in message_lower):
            return """Here's a simple chocolate cake recipe:

**Ingredients:**
- 1¾ cups flour
- 2 cups sugar  
- ¾ cup cocoa powder
- 2 eggs
- 1 cup milk
- ½ cup oil
- 1 tsp vanilla extract
- 1 tsp baking soda

**Instructions:**
1. Preheat oven to 350°F (175°C)
2. Mix dry ingredients in a large bowl
3. Add wet ingredients and mix until smooth
4. Pour into greased 9x13 pan
5. Bake for 30-35 minutes until toothpick comes out clean

**Tips:** Don't overmix the batter, and let it cool completely before frosting!

Need help with any specific cooking techniques?"""
        elif "pasta" in message_lower:
            return """Quick pasta cooking tips:

🍝 **Perfect Pasta**: Use 4-6 quarts of salted water per pound of pasta
⏰ **Timing**: Cook 1-2 minutes less than package directions, finish in sauce
🧂 **Salt the water**: Should taste like seawater for well-seasoned pasta
🫒 **Save pasta water**: Starchy water helps bind sauce to pasta
🔥 **Finish in pan**: Toss cooked pasta with sauce in the pan for best flavor

Popular quick sauces: Aglio e olio (garlic & olive oil), carbonara, or simple tomato sauce!

What type of pasta dish are you making?"""
        else:
            return """I can help with cooking and recipes! Here are some cooking fundamentals:

🔥 **Heat control**: Start with medium heat and adjust as needed
🧂 **Season gradually**: Taste as you go and build flavors
📏 **Prep first**: Have all ingredients ready before you start cooking
🔪 **Sharp knives**: Safer and more efficient than dull ones
⏰ **Don't rush**: Good food takes time to develop flavors

What specific recipe or cooking technique would you like help with?"""

    # Health and lifestyle
    elif any(word in message_lower for word in
             ["health", "fitness", "exercise", "diet", "nutrition", "sleep", "stress"]):
        if "exercise" in message_lower or "fitness" in message_lower:
            return """Fitness tips for busy people:

🏃 **Start small**: Even 10 minutes of activity helps
💪 **Bodyweight exercises**: Push-ups, squats, planks - no gym needed
🚶 **Walk more**: Take stairs, park farther, walk during calls
⏰ **Schedule it**: Treat workouts like important meetings
🎯 **Set realistic goals**: Progress, not perfection
💧 **Stay hydrated**: Water is crucial for performance

What kind of fitness goals are you working toward?"""
        elif "sleep" in message_lower:
            return """Better sleep tips:

🕘 **Consistent schedule**: Same bedtime and wake time daily
📱 **Limit screens**: Blue light interferes with melatonin
🌡️ **Cool room**: 65-68°F (18-20°C) is optimal
☕ **Avoid caffeine**: No coffee after 2 PM
📚 **Wind down routine**: Read, meditate, or light stretching
🛏️ **Comfortable environment**: Dark, quiet, comfortable bedding

Having trouble with any specific sleep issues?"""
        else:
            return "I can provide general wellness tips for fitness, nutrition, sleep, and stress management. Remember, for specific medical concerns, always consult with healthcare professionals. What wellness topic interests you?"

    # Math and calculations
    elif any(word in message_lower for word in
             ["calculate", "math", "equation", "formula", "+", "-", "*", "×", "÷", "plus", "minus", "times",
              "divided"]):
        # Handle simple arithmetic
        if any(pattern in user_message for pattern in ["2+2", "2 + 2", "what is 2+2", "what's 2+2"]):
            return "2 + 2 = 4! 😊\n\nNeed help with any other math calculations?"
        elif any(pattern in user_message for pattern in ["1+1", "1 + 1", "what is 1+1", "what's 1+1"]):
            return "1 + 1 = 2! Simple but fundamental! 😊\n\nWhat other math can I help with?"
        elif "fibonacci" in message_lower:
            return """The Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55...

Each number is the sum of the two preceding ones. Here's Python code:

```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# More efficient version:
def fib_fast(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

Need help with other math concepts?"""
        elif any(op in user_message for op in ["+", "-", "*", "×", "÷", "/"]):
            return "I can help with basic math! For complex calculations, I recommend:\n\n🧮 **Simple arithmetic**: Just ask me directly (like '5 + 3')\n📊 **Advanced math**: Use tools like Wolfram Alpha or calculator apps\n🐍 **Programming**: Python is great for mathematical calculations\n\nWhat specific calculation do you need help with?"
        else:
            return "I can help with mathematical calculations and formulas! What specific calculation do you need help with? I can assist with algebra, geometry, statistics, or provide Python code for mathematical operations."

    # General help and explanations
    elif any(word in message_lower for word in ["what is", "explain", "how does", "definition"]):
        if "api" in message_lower:
            return "An API (Application Programming Interface) is a set of rules and protocols that allows different software applications to communicate with each other. APIs define the methods, data formats, and conventions that applications use to interact."
        elif "machine learning" in message_lower or "ml" in message_lower:
            return "Machine Learning (ML) is a subset of artificial intelligence that enables computers to learn and make decisions from data without being explicitly programmed. Common types include supervised learning, unsupervised learning, and reinforcement learning."
        elif "blockchain" in message_lower:
            return "Blockchain is a distributed ledger technology that maintains a continuously growing list of records (blocks) that are linked and secured using cryptography. It's the technology behind cryptocurrencies like Bitcoin."
        elif "quantum" in message_lower:
            return "Quantum computing uses quantum mechanics principles like superposition and entanglement to process information in ways that classical computers cannot. Quantum bits (qubits) can exist in multiple states simultaneously, potentially solving certain problems exponentially faster."
        else:
            return "I can explain various concepts! What specifically would you like me to explain? I can help with technology, programming, science, or general knowledge topics."

    # Time and date questions
    elif any(word in message_lower for word in ["time", "date", "today", "when"]):
        from datetime import datetime
        current_time = datetime.now()
        return f"Today is {current_time.strftime('%A, %B %d, %Y')} and the current time is {current_time.strftime('%I:%M %p')}. How can I help you with time-related information?"

    # Science and technology
    elif any(word in message_lower for word in ["science", "physics", "chemistry", "biology", "technology"]):
        if "quantum" in message_lower:
            return "Quantum computing uses quantum mechanics principles like superposition and entanglement to process information in ways that classical computers cannot. Quantum bits (qubits) can exist in multiple states simultaneously, potentially solving certain problems exponentially faster."
        elif "dna" in message_lower or "genetics" in message_lower:
            return "DNA (Deoxyribonucleic acid) is the hereditary material in all living organisms. It consists of four nucleotide bases (A, T, G, C) arranged in a double helix structure that stores genetic information."
        else:
            return "I can help with science and technology topics! Are you interested in physics, chemistry, biology, computer science, or another scientific field?"

    # Business and economics
    elif any(word in message_lower for word in ["business", "economics", "finance", "startup", "investment"]):
        return "I can help with business and economics concepts! Topics I can discuss include startup strategies, financial planning, market analysis, investment basics, and business development principles."

    # Health and wellness
    elif any(word in message_lower for word in ["health", "fitness", "nutrition", "exercise", "wellness"]):
        return "I can provide general information about health and wellness topics, but remember that I'm not a medical professional. For specific health concerns, please consult with a healthcare provider. I can discuss general fitness principles, nutrition basics, and wellness strategies."

    # Travel and geography
    elif any(word in message_lower for word in ["travel", "country", "city", "vacation", "tourism"]):
        return "I can help with travel and geography information! Are you looking for information about specific destinations, travel tips, cultural insights, or geographical facts?"

    # Timeline and planning questions
    if any(word in message_lower for word in ["timeline", "planning", "schedule", "when", "time", "hour", "manage"]):
        phase = "planning"
        if any(word in message_lower for word in ["develop", "coding", "build", "implement"]):
            phase = "development"
        elif any(word in message_lower for word in ["demo", "present", "pitch", "show"]):
            phase = "presentation"

        advice = random.choice(assistant.timeline_advice[phase])
        return f"Here's timing advice for the {phase} phase: {advice}\n\nRemember: Time management is crucial in hackathons. Break tasks into small chunks and set regular checkpoints."

    # Technical questions
    elif any(word in message_lower for word in
             ["technical", "code", "programming", "api", "database", "frontend", "backend", "architecture"]):
        category = "architecture"
        if any(word in message_lower for word in ["api", "service", "endpoint"]):
            category = "apis"
        elif any(word in message_lower for word in ["frontend", "ui", "interface", "design", "css"]):
            category = "frontend"
        elif any(word in message_lower for word in ["data", "database", "analysis", "visualization"]):
            category = "data"

        tip = random.choice(assistant.technical_tips[category])
        return f"Technical advice for {category}: {tip}\n\nPro tip: Choose tools and technologies your team already knows well. Hackathons aren't the time to learn completely new frameworks."

    # Common problems and pitfalls
    elif any(word in message_lower for word in
             ["problem", "issue", "stuck", "challenge", "difficult", "help", "error", "bug"]):
        pitfall = random.choice(assistant.pitfall_advice)
        return f"Common hackathon challenge: {pitfall}\n\nDon't panic when things go wrong - it's part of the process! Focus on core functionality first, then add features if time permits."

    # Team formation advice
    elif any(word in message_lower for word in ["team", "formation", "teammates", "members", "partner", "collaborate"]):
        tip = random.choice(assistant.team_tips)
        return f"Great question about team formation! {tip}\n\nRemember: The best teams combine different skills and perspectives. Focus on finding people who are passionate about the problem you want to solve."

    # Project ideas
    elif any(word in message_lower for word in ["project", "idea", "build", "create", "what to make"]):
        # Detect if user mentioned a specific category
        category = None
        for cat in assistant.project_ideas.keys():
            if cat.replace("_", " ") in message_lower or any(word in message_lower for word in cat.split("_")):
                category = cat
                break

        if category:
            idea = random.choice(assistant.project_ideas[category])
            category_name = category.replace("_", " ").title()
            return f"Here's a {category_name} project idea: {idea}\n\nWhen choosing a project, consider: Is it feasible in the time limit? Does it solve a real problem? Can your team's skills handle it? Start simple and add features if time permits."
        else:
            # Random category if no specific one mentioned
            random_category = random.choice(list(assistant.project_ideas.keys()))
            idea = random.choice(assistant.project_ideas[random_category])
            category_name = random_category.replace("_", " ").title()
            return f"Here's a {category_name} project idea: {idea}\n\nTip: Pick something your team is excited about! Passion drives great hackathon results."

    # Role-specific advice
    elif any(role in message_lower for role in assistant.role_advice.keys()):
        for role, advice in assistant.role_advice.items():
            if role in message_lower:
                return f"As a {role}, {advice}\n\nDon't forget to communicate your strengths clearly when introducing yourself to potential teammates!"

    # Judging and presentation
    elif any(word in message_lower for word in ["judge", "judging", "presentation", "demo", "pitch", "win", "winning"]):
        demo_tips = [
            "Practice your demo multiple times - aim for a 3-minute presentation with 2 minutes for questions",
            "Tell a compelling story: What problem does your solution solve? How does it work? What's the impact?",
            "Show, don't just tell - live demos are more engaging than slides",
            "Prepare for technical questions about scalability, security, and business model",
            "Have a backup plan if your demo fails - screenshots or a video can save you"
        ]
        tip = random.choice(demo_tips)
        return f"Presentation advice: {tip}\n\nRemember: Judges see many projects. Make yours memorable with clear value proposition and smooth execution."

    # Motivation and mindset
    elif any(word in message_lower for word in
             ["motivation", "tired", "stressed", "overwhelmed", "give up", "confidence"]):
        motivation_tips = [
            "Remember why you're here - to learn, create, and have fun! The journey matters more than winning.",
            "Take regular breaks. Your brain needs rest to be creative and solve problems effectively.",
            "Celebrate small wins. Every feature working is progress worth acknowledging.",
            "Don't compare your progress to other teams. Focus on making your idea the best it can be.",
            "Ask for help when stuck. The hackathon community is supportive and collaborative."
        ]
        tip = random.choice(motivation_tips)
        return f"Mindset reminder: {tip}\n\nYou've got this! Every experienced developer started with their first hackathon. Focus on learning and enjoying the process."

    # History and culture
    elif any(word in message_lower for word in ["history", "culture", "ancient", "war", "civilization", "museum"]):
        if "world war" in message_lower:
            return "World War II (1939-1945) was a global conflict involving most nations. Key events included the Holocaust, Pearl Harbor attack, D-Day invasion, and the atomic bombs on Japan. It reshaped the modern world and led to the formation of the United Nations."
        elif "ancient" in message_lower:
            return "Ancient civilizations like Egypt, Greece, and Rome laid foundations for modern society. They contributed advances in architecture, philosophy, government, mathematics, and arts that still influence us today."
        else:
            return "I can discuss historical events, cultural topics, and civilizations! What specific period or culture interests you?"

    # Art and creativity
    elif any(word in message_lower for word in ["art", "paint", "draw", "music", "creative", "design", "color"]):
        if "paint" in message_lower or "draw" in message_lower:
            return """Art tips for beginners:

🎨 **Start simple**: Basic shapes and forms before complex subjects
🖍️ **Practice daily**: Even 15 minutes helps build skills
👁️ **Observe closely**: Really look at light, shadows, and proportions
🎭 **Don't fear mistakes**: They're part of learning!
📚 **Study masters**: Look at art you admire and try to understand techniques

**For drawing**: Start with pencil, focus on basic shapes and shading
**For painting**: Begin with acrylics - they're forgiving and versatile

What type of art are you interested in creating?"""
        elif "music" in message_lower:
            return """Music basics:

🎵 **Start with rhythm**: Clap along to songs to develop timing
🎹 **Learn an instrument**: Piano is great for understanding music theory
🎧 **Listen actively**: Focus on different instruments and how they work together
📝 **Music theory**: Understanding scales and chords opens up creativity
🎤 **Practice regularly**: Consistency matters more than long sessions

Popular beginner instruments: Ukulele, keyboard, guitar, or even apps on your phone!

What aspect of music interests you most?"""
        else:
            return "I can help with art, music, and creative projects! Are you interested in visual arts, music, writing, or another creative pursuit?"

    # Technology and gadgets
    elif any(word in message_lower for word in
             ["computer", "phone", "tech", "gadget", "internet", "wifi", "smartphone"]):
        if "slow" in message_lower or "speed" in message_lower:
            return """Tech troubleshooting for slow devices:

💻 **Computer**: Restart regularly, close unused programs, check for malware, free up disk space
📱 **Phone**: Clear app cache, restart, update apps, check storage space
🌐 **Internet**: Restart router, check for interference, run speed test, contact ISP if needed
🧹 **General maintenance**: Keep software updated, uninstall unused apps

Most tech problems can be solved with a simple restart! When did you last restart your device?"""
        else:
            return "I can help with basic tech questions! Computer problems, phone issues, internet connectivity, or general tech advice - what's going on with your technology?"

    # Universal fallback - handle ANY type of question
    else:
        # Analyze the question to provide a thoughtful response
        if "?" in user_message:
            # Try to provide helpful advice even for unknown topics
            helpful_responses = [
                f"""I understand you're asking: "{user_message}"

Let me try to help! While I may not have detailed expertise in every area, I can offer some general guidance:

**I'm knowledgeable about:**
• Programming & Technology (Python, JavaScript, web dev, debugging)
• Cooking & Recipes (baking, pasta, cooking techniques)  
• Science & Math (physics, space, calculations)
• Health & Fitness (exercise, nutrition, sleep)
• Business & Career (startups, interviews, planning)
• Geography & Culture (countries, history, travel)
• Art & Creativity (drawing, music, design)

**For topics outside my expertise**, I can suggest:
- Breaking down complex questions into smaller parts
- Researching authoritative sources online
- Consulting with relevant experts or professionals

What specific aspect would you like help with? I'm here to assist however I can!""",

                f"""Great question! "{user_message}"

Even if this isn't my strongest area, I can try to help by:

1. **Sharing what I know** about related topics
2. **Suggesting approaches** to find good information
3. **Breaking down** the problem into manageable parts
4. **Connecting** it to areas I do know well

I'm particularly good with programming, science, cooking, fitness, business, and general problem-solving. 

Could you tell me more about what you're trying to accomplish? Sometimes the best help comes from understanding the bigger picture!"""
            ]
            return random.choice(helpful_responses)
        else:
            # If it's more of a statement or comment
            conversation_starters = [
                "That's interesting! Tell me more about what you're thinking.",
                "I'd love to help you explore that topic further. What specifically interests you about it?",
                "Thanks for sharing! Is there something specific you'd like to know or discuss about that?",
                "I'm here to help with any questions or topics you'd like to explore. What's on your mind?",
                "Feel free to ask me anything - I can help with programming, hackathons, general knowledge, or just have a conversation!"
            ]
            return random.choice(conversation_starters)


def get_project_ideas(team_skills, theme=""):
    """
    Generate project ideas based on team skills and hackathon theme
    """
    # Curated project ideas based on common skill combinations
    base_ideas = [
        {
            "name": "EcoTracker",
            "description": "Personal carbon footprint tracking app with gamification and community challenges. Users log daily activities and see their environmental impact.",
            "features": ["Daily activity logging", "Carbon footprint calculation", "Achievement system",
                         "Community leaderboards"],
            "complexity": "Intermediate"
        },
        {
            "name": "StudyBuddy AI",
            "description": "Intelligent study companion that adapts to learning styles and creates personalized quiz questions from uploaded materials.",
            "features": ["Document analysis", "Adaptive quizzing", "Progress tracking", "Study recommendations"],
            "complexity": "Advanced"
        },
        {
            "name": "LocalShare",
            "description": "Neighborhood resource sharing platform where community members can lend, borrow, or share tools, skills, and services.",
            "features": ["Item catalog", "Booking system", "User ratings", "Location mapping"],
            "complexity": "Intermediate"
        }
    ]

    # Return a selection based on skills or theme
    return random.sample(base_ideas, min(len(base_ideas), 3))


def get_team_formation_advice(participant_data):
    """
    Provide advice on team formation based on participant data
    """
    name = participant_data.get('name', 'participant')
    role = participant_data.get('role', 'team member')
    experience = participant_data.get('experience_level', 'unknown')
    skills = participant_data.get('skills', [])
    interests = participant_data.get('interests', [])

    # Generate personalized advice based on role and experience
    advice_parts = []

    if role.lower() in ['developer', 'programmer', 'engineer']:
        advice_parts.append(
            "As a developer, you're the technical backbone of the team. Look for a designer to handle UI/UX and someone with business acumen to validate ideas and handle pitching.")
    elif role.lower() in ['designer', 'ui', 'ux']:
        advice_parts.append(
            "Your design skills are crucial for user experience. Partner with developers who can implement your vision and business minds who understand user needs.")
    elif role.lower() in ['business', 'product', 'manager']:
        advice_parts.append(
            "Your strategic thinking and user focus are valuable. Team up with technical implementers and creative designers to build something users actually want.")
    else:
        advice_parts.append(
            f"As a {role}, bring your unique perspective to the team. Look for complementary skills in technical implementation, design, and business strategy.")

    if experience.lower() in ['beginner', 'junior']:
        advice_parts.append(
            "Don't worry about being new - your fresh perspective is valuable! Look for mentors willing to guide you, and contribute your enthusiasm and different viewpoint.")
    elif experience.lower() in ['senior', 'expert', 'advanced']:
        advice_parts.append(
            "Your experience is a huge asset. Consider mentoring newer participants while leveraging your skills to tackle complex challenges.")

    advice_parts.append(
        f"Based on your interests in {', '.join(interests[:3]) if interests else 'various areas'}, look for projects that excite you personally - passion drives great hackathon results!")

    return " ".join(advice_parts)


def get_comprehensive_hackathon_help(query):
    """
    Enhanced AI assistant using Gemini API for comprehensive hackathon guidance
    """
    return gemini_assistant.generate_response(query, context_type="hackathon")


def get_ai_suggestion(query):
    """
    General AI suggestions using Gemini with local fallback
    """
    # Try Gemini first
    try:
        if gemini_assistant.is_available():
            return gemini_assistant.generate_response(query, context_type="general")
    except Exception as e:
        print(f"Gemini AI error: {e}")

    # Fallback to local assistant
    return get_local_ai_suggestion(query)


def get_project_ideas(theme=None):
    """
    Get project ideas using Gemini API
    """
    if theme:
        query = f"Suggest innovative project ideas for a hackathon with the theme '{theme}'. Provide specific, implementable ideas with brief descriptions."
    else:
        query = "Suggest innovative project ideas for hackathons across different categories like AI/ML, web development, mobile apps, social impact, and fintech."

    return gemini_assistant.generate_response(query, context_type="hackathon")


def get_team_formation_advice():
    """
    Get team formation advice using Gemini API
    """
    query = "Provide comprehensive advice on forming effective hackathon teams, including role distribution, team dynamics, and collaboration strategies."
    return gemini_assistant.generate_response(query, context_type="hackathon")


def get_hackathon_resources():
    """
    Get hackathon resources using Gemini API
    """
    query = "Provide a comprehensive list of useful resources for hackathon participants including tools, APIs, frameworks, and best practices."
    return gemini_assistant.generate_response(query, context_type="hackathon")


def get_comprehensive_hackathon_help_old(query):
    """
    Provide comprehensive answers to all hackathon-related questions
    """
    query_lower = query.lower()

    # FAQ-style responses for common questions
    faq_responses = {
        "what is a hackathon": "A hackathon is a time-limited event (usually 24-48 hours) where individuals and teams collaborate to build software projects, hardware prototypes, or solve specific challenges. The goal is to create a working prototype or solution within the time constraint, often competing for prizes and recognition.",

        "how long": "Most hackathons last 24-48 hours, though some can be shorter (8-12 hours) or longer (up to a week). The time constraint is designed to encourage rapid prototyping and creative problem-solving.",

        "what to bring": "Bring your laptop, chargers, any hardware you might need, comfortable clothes, toiletries for overnight events, snacks, and a positive attitude! Most hackathons provide food, drinks, and basic supplies.",

        "how to prepare": "Research the theme/challenges beforehand, practice with tools you might use, form a team in advance (if possible), brainstorm project ideas, and get familiar with APIs or datasets that might be helpful. Also, get plenty of sleep before the event!",

        "team size": "Most hackathons allow teams of 2-5 people, with 3-4 being the sweet spot. This size allows for role diversity (developer, designer, business person) while keeping coordination manageable.",

        "what to build": "Build something that solves a real problem, is technically feasible within the time limit, and showcases your team's skills. Focus on creating a working prototype rather than a perfect product. The judges want to see innovation, execution, and impact potential.",

        "how to win": "Winning comes from solving a real problem elegantly, having a working demo, presenting clearly, and showing impact potential. Technical complexity isn't always better - simple, well-executed solutions often win. Focus on user experience and clear value proposition.",

        "what if no experience": "No problem! Hackathons welcome all skill levels. Focus on learning, contributing what you can, and collaborating with more experienced teammates. Your fresh perspective and enthusiasm are valuable. Many successful teams include beginners.",

        "tools to use": "Use tools and technologies you're already familiar with. Popular choices include: React/Vue for frontend, Node.js/Python for backend, Firebase/Supabase for databases, Figma for design, GitHub for version control, and cloud platforms like Vercel or Netlify for deployment."
    }

    # Check for direct FAQ matches
    for question, answer in faq_responses.items():
        if question in query_lower or any(word in query_lower for word in question.split()):
            return f"{answer}\n\nNeed more specific advice? Feel free to ask about team formation, project ideas, or technical implementation!"

    # Technology-specific advice
    tech_advice = {
        "python": "Python is excellent for hackathons! Use Flask/FastAPI for web backends, Django for full-stack apps, Pandas for data analysis, and libraries like OpenCV or scikit-learn for AI projects. The ecosystem is rich and development is fast.",

        "javascript": "JavaScript is perfect for hackathons - you can build full-stack apps with one language! Use React/Vue for frontend, Node.js/Express for backend, and deploy easily to Vercel or Netlify. The rapid development cycle is ideal for time constraints.",

        "react": "React is great for hackathons! Use Create React App or Vite for quick setup, component libraries like Material-UI or Chakra UI for fast styling, and focus on building functional components. Don't over-engineer - functional is better than perfect.",

        "mobile": "For mobile hackathons, React Native or Flutter are excellent for cross-platform development. If you know web technologies, try Progressive Web Apps (PWAs) - they work on mobile and are faster to develop than native apps.",

        "ai": "For AI projects, use pre-trained models and APIs rather than training from scratch. OpenAI GPT, Google Vision API, or Hugging Face models can add intelligence quickly. Focus on the application, not the AI development.",

        "blockchain": "For blockchain hackathons, use existing platforms like Ethereum, Polygon, or Solana. Focus on the use case and user experience rather than building blockchain infrastructure. Tools like Hardhat and Remix IDE speed up development."
    }

    for tech, advice in tech_advice.items():
        if tech in query_lower:
            return f"Technology advice for {tech}: {advice}\n\nRemember: Choose tools your team knows well. Hackathons aren't the time to learn completely new technologies from scratch."

    # Fall back to general hackathon advice
    general_tips = [
        "Focus on solving a real problem that people actually face.",
        "Keep your scope realistic - it's better to have a working simple app than a broken complex one.",
        "Make sure your demo tells a compelling story about your solution.",
        "Practice your pitch beforehand and time it properly.",
        "Don't forget to test your app on different devices before the presentation."
    ]
    return f"Here's some general hackathon advice: {random.choice(general_tips)}\n\nFor more specific help, try asking about team formation, project ideas, or technical implementation!"


def get_hackathon_resources():
    """
    Provide a list of useful resources for hackathon participants
    """
    return {
        "design_tools": [
            "Figma - Free collaborative design tool",
            "Canva - Quick graphics and presentations",
            "Unsplash - Free high-quality photos",
            "Google Fonts - Free web fonts",
            "Coolors.co - Color palette generator"
        ],
        "development_tools": [
            "GitHub - Version control and collaboration",
            "Visual Studio Code - Free code editor",
            "Postman - API testing and documentation",
            "Firebase - Backend as a service",
            "Vercel/Netlify - Easy deployment platforms"
        ],
        "api_resources": [
            "RapidAPI - Marketplace for APIs",
            "OpenAI API - AI and language models",
            "Stripe API - Payment processing",
            "Google Maps API - Location services",
            "Twilio API - SMS and communication"
        ],
        "learning_resources": [
            "MDN Web Docs - Web development reference",
            "Stack Overflow - Programming Q&A",
            "YouTube tutorials - Video learning",
            "Codecademy - Interactive coding lessons",
            "FreeCodeCamp - Free coding bootcamp"
        ]
    }
