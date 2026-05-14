from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Universal Computer Centre | Bissau</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;800&display=swap" rel="stylesheet">
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/aos/2.3.4/aos.css">
        <style>
            body { font-family: 'Plus Jakarta Sans', sans-serif; background-color: #020617; color: #f8fafc; }
            .glass { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(12px); border: 1px solid rgba(255, 255, 255, 0.1); }
            .text-gradient { background: linear-gradient(to right, #38bdf8, #818cf8); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
            .hero-glow { position: absolute; top: -10%; left: 50%; transform: translateX(-50%); width: 80%; height: 500px; background: radial-gradient(circle, rgba(56,189,248,0.15) 0%, rgba(2,6,23,0) 70%); z-index: -1; }
        </style>
    </head>
    <body class="overflow-x-hidden">

    <div class="hero-glow"></div>

    <!-- Navigation -->
    <nav class="flex justify-between items-center px-8 py-6 max-w-7xl mx-auto">
        <div class="text-2xl font-extrabold tracking-tighter">UNIVERSAL<span class="text-sky-500">.</span></div>
        <a href="https://wa.me/917340369081" class="bg-sky-500 text-slate-900 px-6 py-2 rounded-full text-sm font-bold hover:bg-sky-400 transition">Enquiry</a>
    </nav>

    <!-- Hero -->
    <section class="max-w-7xl mx-auto px-8 py-20 text-center">
        <div data-aos="fade-up" class="inline-block px-4 py-1.5 mb-6 glass rounded-full text-xs font-bold text-sky-400">
            📍 BISSAU, JHUNJHUNU (RAJASTHAN)
        </div>
        <h1 data-aos="fade-up" class="text-5xl md:text-7xl font-extrabold mb-6 leading-tight">
            Level Up Your <br><span class="text-gradient">Career & Skills</span>
        </h1>
        <p data-aos="fade-up" class="text-slate-400 max-w-xl mx-auto mb-10 text-lg">
            Rajasthan's leading center for AI, RSCIT, and Professional Accounting. Build your future with experts.
        </p>
    </section>

    <!-- Professional Gallery (Photos Added Here) -->
    <section class="max-w-7xl mx-auto px-8 py-12">
        <h2 class="text-3xl font-bold mb-10 text-center">Campus Highlights</h2>
        <div class="grid grid-cols-2 md:grid-cols-4 gap-4 h-[500px] md:h-[600px]">
            
            <!-- Photo 1: Certificate Ceremony -->
            <img data-aos="zoom-in" src="https://i.postimg.cc/kVHkbRTm/IMG-20260514-134922.jpg" 
                 class="w-full h-full object-cover rounded-[2rem] border border-white/10 hover:scale-[1.02] transition duration-500 shadow-2xl">
            
            <div class="grid gap-4">
                <!-- Photo 2: Lab Setup -->
                <img data-aos="zoom-in" data-aos-delay="100" src="https://i.postimg.cc/QV1RFt1r/IMG-20260514-134932.jpg" 
                     class="w-full h-full object-cover rounded-[2rem] border border-white/10">
                <!-- Photo 3: Interaction -->
                <img data-aos="zoom-in" data-aos-delay="200" src="https://i.postimg.cc/Wh7C7H93/IMG-20260514-134945.jpg" 
                     class="w-full h-full object-cover rounded-[2rem] border border-white/10">
            </div>
            
            <!-- Photo 4: Main Banner -->
            <img data-aos="zoom-in" data-aos-delay="300" src="https://i.postimg.cc/rK939Php/IMG-20260514-134955.jpg" 
                 class="w-full h-full object-cover rounded-[2rem] col-span-1 md:col-span-2 border border-white/10 shadow-2xl">
        </div>
    </section>

    <!-- Courses Grid -->
    <section class="max-w-7xl mx-auto px-8 py-24">
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div data-aos="fade-up" class="glass p-8 rounded-[2.5rem]">
                <div class="text-sky-400 font-bold mb-4">01. AI ADVANCE</div>
                <h3 class="text-2xl font-bold mb-4 text-white">Full AI Master</h3>
                <p class="text-slate-500 text-sm mb-6">Learn Generative AI, Prompt Engineering, and Future Tech.</p>
                <div class="h-px bg-white/10 w-full mb-6"></div>
                <ul class="space-y-2 text-slate-400 text-sm">
                    <li>✓ AI Basics</li>
                    <li>✓ AI Advance Tools</li>
                    <li>✓ Full Diploma</li>
                </ul>
            </div>

            <div data-aos="fade-up" data-aos-delay="100" class="glass p-8 rounded-[2.5rem] border-sky-500/30">
                <div class="text-sky-400 font-bold mb-4">02. GOVT COURSE</div>
                <h3 class="text-2xl font-bold mb-4 text-white">RSCIT Official</h3>
                <p class="text-slate-500 text-sm mb-6">Rajasthan Govt. approved certification for all govt. jobs.</p>
                <div class="h-px bg-white/10 w-full mb-6"></div>
                <ul class="space-y-2 text-slate-400 text-sm">
                    <li>✓ Computer Basics</li>
                    <li>✓ MS Office Suite</li>
                    <li>✓ RKCL Certification</li>
                </ul>
            </div>

            <div data-aos="fade-up" data-aos-delay="200" class="glass p-8 rounded-[2.5rem]">
                <div class="text-sky-400 font-bold mb-4">03. FINANCE</div>
                <h3 class="text-2xl font-bold mb-4 text-white">Tally & Excel</h3>
                <p class="text-slate-500 text-sm mb-6">Professional accounting and data management skills.</p>
                <div class="h-px bg-white/10 w-full mb-6"></div>
                <ul class="space-y-2 text-slate-400 text-sm">
                    <li>✓ Tally Prime + GST</li>
                    <li>✓ Advance Excel</li>
                    <li>✓ Data Visualization</li>
                </ul>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="max-w-7xl mx-auto px-8 py-20 text-center border-t border-white/5">
        <h2 class="text-3xl font-bold mb-4">Ready to Join?</h2>
        <p class="text-slate-500 mb-8">Main Market, Bissau (Jhunjhunu)</p>
        <div class="flex flex-col md:flex-row justify-center gap-6 items-center">
            <a href="tel:+917340369081" class="text-xl font-bold hover:text-sky-400 transition">+91 73403 69081</a>
            <a href="https://wa.me/917340369081" class="bg-green-600 px-8 py-3 rounded-2xl font-bold hover:bg-green-500 transition shadow-lg shadow-green-600/20">Chat on WhatsApp</a>
        </div>
        <p class="mt-16 text-xs text-slate-700 uppercase tracking-widest">© 2026 Universal Computer Centre Bissau</p>
    </footer>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/aos/2.3.4/aos.js"></script>
    <script> AOS.init({ duration: 800, once: true }); </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)