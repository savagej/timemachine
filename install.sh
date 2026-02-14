#!/bin/bash
# Time Crystal Communicator - uv Installation Script

echo "🔮 Time Crystal Communicator - Quick Setup with uv"
echo "=================================================="
echo ""

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "📦 uv not found. Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    
    # Add uv to PATH for this session
    export PATH="$HOME/.cargo/bin:$PATH"
    
    echo "✓ uv installed!"
    echo ""
else
    echo "✓ uv is already installed"
    echo ""
fi

# Ask which version to install
echo "Which version would you like to install?"
echo "  1) Basic version (no API needed)"
echo "  2) AI-powered version (requires API key)"
echo ""
read -p "Enter choice (1 or 2): " choice

case $choice in
    1)
        echo ""
        echo "📦 Installing basic version..."
        uv pip install -e .
        
        if [ $? -eq 0 ]; then
            echo ""
            echo "✅ Installation complete!"
            echo ""
            echo "🚀 Try it out:"
            echo "   timecrystal"
            echo ""
        else
            echo ""
            echo "❌ Installation failed. Please check errors above."
        fi
        ;;
    2)
        echo ""
        echo "📦 Installing AI-powered version..."
        uv pip install -e .[ai]
        
        if [ $? -eq 0 ]; then
            echo ""
            echo "✅ Installation complete!"
            echo ""
            echo "📝 Next steps:"
            echo "   1. Get API key from: https://console.anthropic.com/"
            echo "   2. Set it: export ANTHROPIC_API_KEY='sk-ant-your-key-here'"
            echo "   3. Make it permanent: echo 'export ANTHROPIC_API_KEY=\"sk-ant-...\"' >> ~/.bashrc"
            echo ""
            echo "🚀 Then try it:"
            echo "   timecrystal-ai"
            echo ""
        else
            echo ""
            echo "❌ Installation failed. Please check errors above."
        fi
        ;;
    *)
        echo ""
        echo "Invalid choice. Please run again and choose 1 or 2."
        exit 1
        ;;
esac

echo "📚 For help, see README.md or type 'help' inside the crystal"
echo ""
