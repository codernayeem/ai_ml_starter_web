"""
Automated PDF Generator for Datathon Presentation
This script uses Playwright to automatically generate a PDF from the web presentation.
"""

import asyncio
import sys
import subprocess
import os

def install_playwright():
    """Install playwright if not already installed"""
    try:
        import playwright
        print("✓ Playwright is already installed")
        return True
    except ImportError:
        print("Installing Playwright...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "playwright"])
            subprocess.check_call([sys.executable, "-m", "playwright", "install", "chromium"])
            print("✓ Playwright installed successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"✗ Failed to install Playwright: {e}")
            return False

async def generate_pdf():
    """Generate PDF using Playwright"""
    try:
        from playwright.async_api import async_playwright
        
        async with async_playwright() as p:
            print("🚀 Starting PDF generation...")
            
            # Launch browser
            browser = await p.chromium.launch()
            page = await browser.new_page()
            
            # Navigate to the print page
            print("📄 Loading presentation...")
            await page.goto("http://localhost:8000/all_in_one.html")
            
            # Wait for all content to load
            print("⏳ Waiting for slides and LaTeX to load...")
            await page.wait_for_selector("#printInstructions", state="visible", timeout=60000)
            
            # Additional wait for MathJax rendering
            await page.wait_for_timeout(3000)
            
            # Generate PDF
            print("📝 Generating PDF...")
            pdf_path = "Datathon_AI_ML_Overview_Presentation.pdf"
            await page.pdf(
                path=pdf_path,
                format="A4",
                landscape=True,
                margin={
                    "top": "0.5in",
                    "bottom": "0.5in", 
                    "left": "0.5in",
                    "right": "0.5in"
                },
                print_background=True
            )
            
            await browser.close()
            
            print(f"✅ PDF generated successfully: {pdf_path}")
            print(f"📁 Location: {os.path.abspath(pdf_path)}")
            
    except Exception as e:
        print(f"✗ Error generating PDF: {e}")
        return False
    
    return True

def main():
    print("===============================================")
    print("    Automated PDF Generator")
    print("    Datathon & AI/ML Overview Presentation") 
    print("===============================================")
    print()
    
    # Check if HTTP server is running
    print("🔍 Checking if HTTP server is running...")
    try:
        import urllib.request
        urllib.request.urlopen("http://localhost:8000", timeout=2)
        print("✓ HTTP server is running at localhost:8000")
    except:
        print("✗ HTTP server not detected. Please run: python -m http.server 8000")
        input("Press Enter to exit...")
        return
    
    # Install playwright if needed
    if not install_playwright():
        print("Manual installation required:")
        print("1. pip install playwright")
        print("2. playwright install chromium")
        input("Press Enter to exit...")
        return
    
    # Generate PDF
    try:
        asyncio.run(generate_pdf())
        print()
        print("🎉 PDF generation complete!")
        print("You can now share the PDF file for approval.")
    except KeyboardInterrupt:
        print("\n⚠️ Generation cancelled by user")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()