"""
AI Expense Tracker - Architecture Diagram Generator
Generates all architectural diagrams for the project
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
import numpy as np

# Set style
plt.style.use('seaborn-v0_8-darkgrid')

def create_system_architecture():
    """Generate System Architecture Diagram"""
    fig, ax = plt.subplots(figsize=(16, 12))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # Title
    ax.text(5, 9.5, 'AI-Powered Expense Tracker - System Architecture', 
            ha='center', va='top', fontsize=20, fontweight='bold')
    
    # Frontend Layer
    frontend = FancyBboxPatch((0.5, 7.5), 2, 1.2, boxstyle="round,pad=0.1", 
                              edgecolor='#2196F3', facecolor='#E3F2FD', linewidth=2)
    ax.add_patch(frontend)
    ax.text(1.5, 8.3, 'Frontend Layer', ha='center', fontsize=11, fontweight='bold')
    ax.text(1.5, 8.0, 'React/Flutter', ha='center', fontsize=9)
    ax.text(1.5, 7.7, '• Dashboard\n• AI Chat Interface\n• Analytics View', ha='center', fontsize=8)
    
    # API Gateway
    api = FancyBboxPatch((3.5, 7.5), 1.8, 1.2, boxstyle="round,pad=0.1",
                         edgecolor='#4CAF50', facecolor='#E8F5E9', linewidth=2)
    ax.add_patch(api)
    ax.text(4.4, 8.3, 'API Gateway', ha='center', fontsize=11, fontweight='bold')
    ax.text(4.4, 8.0, 'Node.js/Express', ha='center', fontsize=9)
    ax.text(4.4, 7.7, '• Auth\n• Rate Limiting\n• Routing', ha='center', fontsize=8)
    
    # Backend Services
    backend = FancyBboxPatch((6.2, 7.5), 3, 1.2, boxstyle="round,pad=0.1",
                            edgecolor='#FF9800', facecolor='#FFF3E0', linewidth=2)
    ax.add_patch(backend)
    ax.text(7.7, 8.3, 'Backend Services', ha='center', fontsize=11, fontweight='bold')
    ax.text(7.7, 8.0, 'Node.js/Python', ha='center', fontsize=9)
    ax.text(7.7, 7.7, '• Expense Management  • User Profile  • Analytics Engine', 
            ha='center', fontsize=8)
    
    # AI Processing Layer (CORE)
    ai_layer = FancyBboxPatch((0.5, 5.2), 8.7, 1.8, boxstyle="round,pad=0.1",
                             edgecolor='#9C27B0', facecolor='#F3E5F5', linewidth=3)
    ax.add_patch(ai_layer)
    ax.text(4.85, 6.7, '🧠 AI Intelligence Layer (Multi-Agent System)', 
            ha='center', fontsize=12, fontweight='bold', color='#6A1B9A')
    
    # AI Agents
    agents = [
        ('Categorization\nAgent', 1.3, 5.6, '#CE93D8'),
        ('Pattern\nAnalyzer', 2.8, 5.6, '#BA68C8'),
        ('Forecasting\nAgent', 4.3, 5.6, '#AB47BC'),
        ('Insight\nGenerator', 5.8, 5.6, '#9C27B0'),
        ('Financial\nAdvisor', 7.3, 5.6, '#8E24AA'),
        ('NLP Query\nEngine', 8.6, 5.6, '#7B1FA2')
    ]
    
    for name, x, y, color in agents:
        agent = FancyBboxPatch((x-0.4, y-0.3), 0.8, 0.7, boxstyle="round,pad=0.05",
                              edgecolor=color, facecolor=color, alpha=0.3, linewidth=2)
        ax.add_patch(agent)
        ax.text(x, y, name, ha='center', va='center', fontsize=8, fontweight='bold')
    
    # Data Layer
    data_layer = FancyBboxPatch((0.5, 3.2), 8.7, 1.5, boxstyle="round,pad=0.1",
                               edgecolor='#F44336', facecolor='#FFEBEE', linewidth=2)
    ax.add_patch(data_layer)
    ax.text(4.85, 4.4, 'Data Storage Layer', ha='center', fontsize=11, fontweight='bold')
    
    # Databases
    db1 = FancyBboxPatch((1, 3.5), 1.5, 0.6, boxstyle="round,pad=0.05",
                        edgecolor='#D32F2F', facecolor='#FFCDD2', linewidth=2)
    ax.add_patch(db1)
    ax.text(1.75, 3.8, 'MongoDB\nTransactions', ha='center', fontsize=8)
    
    db2 = FancyBboxPatch((3, 3.5), 1.5, 0.6, boxstyle="round,pad=0.05",
                        edgecolor='#D32F2F', facecolor='#FFCDD2', linewidth=2)
    ax.add_patch(db2)
    ax.text(3.75, 3.8, 'PostgreSQL\nUser Profiles', ha='center', fontsize=8)
    
    db3 = FancyBboxPatch((5, 3.5), 1.5, 0.6, boxstyle="round,pad=0.05",
                        edgecolor='#D32F2F', facecolor='#FFCDD2', linewidth=2)
    ax.add_patch(db3)
    ax.text(5.75, 3.8, 'Redis\nCache/Sessions', ha='center', fontsize=8)
    
    db4 = FancyBboxPatch((7, 3.5), 1.5, 0.6, boxstyle="round,pad=0.05",
                        edgecolor='#D32F2F', facecolor='#FFCDD2', linewidth=2)
    ax.add_patch(db4)
    ax.text(7.75, 3.8, 'Vector DB\nAI Embeddings', ha='center', fontsize=8)
    
    # External Services
    ext_layer = FancyBboxPatch((0.5, 1.2), 8.7, 1.5, boxstyle="round,pad=0.1",
                              edgecolor='#00BCD4', facecolor='#E0F7FA', linewidth=2)
    ax.add_patch(ext_layer)
    ax.text(4.85, 2.4, 'External Services & AI Models', ha='center', fontsize=11, fontweight='bold')
    
    services = [
        ('OpenAI\nGPT-4', 1.5, 1.6),
        ('LangChain\nOrchestration', 3.2, 1.6),
        ('Sklearn\nML Models', 4.9, 1.6),
        ('Prophet\nForecasting', 6.6, 1.6),
        ('Auth\nService', 8.2, 1.6)
    ]
    
    for name, x, y in services:
        service = FancyBboxPatch((x-0.5, y-0.25), 1, 0.5, boxstyle="round,pad=0.05",
                                edgecolor='#0097A7', facecolor='#B2EBF2', linewidth=1.5)
        ax.add_patch(service)
        ax.text(x, y, name, ha='center', va='center', fontsize=7.5)
    
    # Arrows
    arrow_props = dict(arrowstyle='->', lw=2, color='#424242')
    
    # Frontend to API
    ax.annotate('', xy=(3.5, 8.1), xytext=(2.5, 8.1), arrowprops=arrow_props)
    # API to Backend
    ax.annotate('', xy=(6.2, 8.1), xytext=(5.3, 8.1), arrowprops=arrow_props)
    # Backend to AI
    ax.annotate('', xy=(4.85, 7.5), xytext=(4.85, 7.0), arrowprops=arrow_props)
    # AI to Data
    ax.annotate('', xy=(4.85, 5.2), xytext=(4.85, 4.7), arrowprops=arrow_props)
    # Data to External
    ax.annotate('', xy=(4.85, 3.2), xytext=(4.85, 2.7), arrowprops=arrow_props)
    
    # Security Badge
    security = Circle((9.5, 9), 0.35, color='#4CAF50', alpha=0.3)
    ax.add_patch(security)
    ax.text(9.5, 9, '🔒', ha='center', va='center', fontsize=20)
    ax.text(9.5, 8.5, 'Encrypted\nSecure', ha='center', fontsize=7, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('architecture/images/01_system_architecture.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Generated: 01_system_architecture.png")


def create_ai_processing_flow():
    """Generate AI Processing Pipeline"""
    fig, ax = plt.subplots(figsize=(16, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    ax.text(5, 9.5, 'AI Processing Pipeline - Expense Intelligence Flow', 
            ha='center', va='top', fontsize=18, fontweight='bold')
    
    # Pipeline stages
    stages = [
        ('Input\nExpense Data', 1, 7, '#2196F3', '💰'),
        ('NLP\nProcessing', 2.5, 7, '#4CAF50', '📝'),
        ('Categorization\nAI', 4, 7, '#FF9800', '🏷️'),
        ('Pattern\nDetection', 5.5, 7, '#9C27B0', '🔍'),
        ('Insight\nGeneration', 7, 7, '#F44336', '💡'),
        ('Action\nRecommendation', 8.5, 7, '#00BCD4', '✅')
    ]
    
    for i, (name, x, y, color, emoji) in enumerate(stages):
        # Box
        box = FancyBboxPatch((x-0.5, y-0.4), 1, 0.9, boxstyle="round,pad=0.08",
                            edgecolor=color, facecolor=color, alpha=0.3, linewidth=2.5)
        ax.add_patch(box)
        ax.text(x, y+0.2, emoji, ha='center', fontsize=20)
        ax.text(x, y-0.15, name, ha='center', fontsize=9, fontweight='bold')
        
        # Arrow to next stage
        if i < len(stages) - 1:
            arrow = FancyArrowPatch((x+0.5, y), (stages[i+1][1]-0.5, stages[i+1][2]),
                                   arrowstyle='->', mutation_scale=25, lw=2.5, color='#424242')
            ax.add_patch(arrow)
    
    # Detailed sub-processes
    details_y = 5
    
    # NLP Processing Details
    nlp_box = FancyBboxPatch((0.3, details_y-0.8), 2, 1.6, boxstyle="round,pad=0.08",
                            edgecolor='#4CAF50', facecolor='#E8F5E9', linewidth=1.5, linestyle='--')
    ax.add_patch(nlp_box)
    ax.text(1.3, details_y+0.6, 'NLP Processing', ha='center', fontsize=10, fontweight='bold', color='#2E7D32')
    ax.text(1.3, details_y+0.3, '• Text Cleaning', ha='center', fontsize=8)
    ax.text(1.3, details_y+0.05, '• Tokenization', ha='center', fontsize=8)
    ax.text(1.3, details_y-0.2, '• Entity Extraction', ha='center', fontsize=8)
    ax.text(1.3, details_y-0.45, '• Semantic Analysis', ha='center', fontsize=8)
    
    # Categorization Details
    cat_box = FancyBboxPatch((2.8, details_y-0.8), 2, 1.6, boxstyle="round,pad=0.08",
                            edgecolor='#FF9800', facecolor='#FFF3E0', linewidth=1.5, linestyle='--')
    ax.add_patch(cat_box)
    ax.text(3.8, details_y+0.6, 'AI Categorization', ha='center', fontsize=10, fontweight='bold', color='#E65100')
    ax.text(3.8, details_y+0.3, '• Rule-Based Filter', ha='center', fontsize=8)
    ax.text(3.8, details_y+0.05, '• ML Classification', ha='center', fontsize=8)
    ax.text(3.8, details_y-0.2, '• Confidence Scoring', ha='center', fontsize=8)
    ax.text(3.8, details_y-0.45, '• Feedback Learning', ha='center', fontsize=8)
    
    # Pattern Detection Details
    pattern_box = FancyBboxPatch((5.3, details_y-0.8), 2, 1.6, boxstyle="round,pad=0.08",
                                edgecolor='#9C27B0', facecolor='#F3E5F5', linewidth=1.5, linestyle='--')
    ax.add_patch(pattern_box)
    ax.text(6.3, details_y+0.6, 'Pattern Analysis', ha='center', fontsize=10, fontweight='bold', color='#6A1B9A')
    ax.text(6.3, details_y+0.3, '• Trend Detection', ha='center', fontsize=8)
    ax.text(6.3, details_y+0.05, '• Anomaly Detection', ha='center', fontsize=8)
    ax.text(6.3, details_y-0.2, '• Behavioral Analysis', ha='center', fontsize=8)
    ax.text(6.3, details_y-0.45, '• Time Series Analysis', ha='center', fontsize=8)
    
    # Insight Generation Details
    insight_box = FancyBboxPatch((7.8, details_y-0.8), 2, 1.6, boxstyle="round,pad=0.08",
                                edgecolor='#F44336', facecolor='#FFEBEE', linewidth=1.5, linestyle='--')
    ax.add_patch(insight_box)
    ax.text(8.8, details_y+0.6, 'Insight Generation', ha='center', fontsize=10, fontweight='bold', color='#C62828')
    ax.text(8.8, details_y+0.3, '• LLM Processing', ha='center', fontsize=8)
    ax.text(8.8, details_y+0.05, '• Context Building', ha='center', fontsize=8)
    ax.text(8.8, details_y-0.2, '• Explanation Gen', ha='center', fontsize=8)
    ax.text(8.8, details_y-0.45, '• Actionable Tips', ha='center', fontsize=8)
    
    # ML Models Layer
    ml_y = 2.5
    ax.text(5, ml_y+1.2, 'Machine Learning Models & AI Components', 
            ha='center', fontsize=11, fontweight='bold', color='#1565C0')
    
    models = [
        ('Random Forest\nClassifier', 1.5, ml_y, '#1976D2'),
        ('LSTM Network\nForecasting', 3.5, ml_y, '#1976D2'),
        ('GPT-4\nNL Understanding', 5.5, ml_y, '#1976D2'),
        ('Isolation Forest\nAnomaly Detect', 7.5, ml_y, '#1976D2')
    ]
    
    for name, x, y, color in models:
        model = FancyBboxPatch((x-0.6, y-0.3), 1.2, 0.7, boxstyle="round,pad=0.05",
                              edgecolor=color, facecolor='#BBDEFB', linewidth=1.5)
        ax.add_patch(model)
        ax.text(x, y, name, ha='center', va='center', fontsize=8)
    
    # Feedback Loop
    feedback = FancyArrowPatch((8.5, 6.6), (2.5, 6.6), arrowstyle='<->', 
                              mutation_scale=20, lw=2, color='#E91E63', linestyle='--')
    ax.add_patch(feedback)
    ax.text(5.5, 6.3, 'Continuous Learning Feedback Loop', ha='center', 
            fontsize=9, color='#E91E63', fontweight='bold')
    
    # Output
    output_box = FancyBboxPatch((3.5, 0.3), 3, 1, boxstyle="round,pad=0.1",
                               edgecolor='#4CAF50', facecolor='#C8E6C9', linewidth=2.5)
    ax.add_patch(output_box)
    ax.text(5, 1, '📊 Intelligent Insights Output', ha='center', fontsize=11, fontweight='bold')
    ax.text(5, 0.65, 'Categorized Expenses | Spending Patterns | Predictions | Recommendations', 
            ha='center', fontsize=8)
    
    plt.tight_layout()
    plt.savefig('architecture/images/02_ai_processing_flow.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Generated: 02_ai_processing_flow.png")


def create_data_flow_diagram():
    """Generate Data Flow Diagram"""
    fig, ax = plt.subplots(figsize=(14, 11))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    ax.text(5, 9.7, 'Data Flow & Information Architecture', 
            ha='center', va='top', fontsize=18, fontweight='bold')
    
    # User Interaction
    user = Circle((5, 8.5), 0.4, color='#2196F3', alpha=0.4)
    ax.add_patch(user)
    ax.text(5, 8.5, '👤', ha='center', va='center', fontsize=25)
    ax.text(5, 7.9, 'User', ha='center', fontsize=10, fontweight='bold')
    
    # Input Methods
    inputs = [
        ('Manual Entry', 1.5, 6.5, '#4CAF50'),
        ('Voice Input', 3.5, 6.5, '#FF9800'),
        ('SMS Parse', 5, 6.5, '#9C27B0'),
        ('Bank API', 6.5, 6.5, '#F44336'),
        ('Receipt Scan', 8.5, 6.5, '#00BCD4')
    ]
    
    for name, x, y, color in inputs:
        box = FancyBboxPatch((x-0.6, y-0.3), 1.2, 0.6, boxstyle="round,pad=0.05",
                            edgecolor=color, facecolor=color, alpha=0.3, linewidth=2)
        ax.add_patch(box)
        ax.text(x, y, name, ha='center', va='center', fontsize=8, fontweight='bold')
        
        # Arrow from user
        arrow = FancyArrowPatch((5, 8.1), (x, y+0.3), arrowstyle='->', 
                               mutation_scale=15, lw=1.5, color=color, alpha=0.6)
        ax.add_patch(arrow)
    
    # Data Processing Hub
    hub = FancyBboxPatch((3.5, 4.5), 3, 1.2, boxstyle="round,pad=0.1",
                        edgecolor='#6A1B9A', facecolor='#E1BEE7', linewidth=3)
    ax.add_patch(hub)
    ax.text(5, 5.4, '⚙️ Data Processing Hub', ha='center', fontsize=12, fontweight='bold')
    ax.text(5, 5, 'Validation → Transformation → Enrichment', ha='center', fontsize=9)
    
    # Arrows from inputs to hub
    for name, x, y, color in inputs:
        arrow = FancyArrowPatch((x, y-0.3), (5, 5.7), arrowstyle='->', 
                               mutation_scale=15, lw=1.5, color='#424242', alpha=0.5)
        ax.add_patch(arrow)
    
    # Storage Layer
    storage_y = 3
    ax.text(5, storage_y+0.8, 'Storage & Persistence Layer', 
            ha='center', fontsize=11, fontweight='bold')
    
    storages = [
        ('Transaction\nDB', 1.5, storage_y, '🗄️'),
        ('User Profile\nDB', 3.5, storage_y, '👤'),
        ('AI Models\nStorage', 5.5, storage_y, '🧠'),
        ('Analytics\nCache', 7.5, storage_y, '📊')
    ]
    
    for name, x, y, emoji in storages:
        storage = FancyBboxPatch((x-0.5, y-0.35), 1, 0.7, boxstyle="round,pad=0.05",
                                edgecolor='#D32F2F', facecolor='#FFCDD2', linewidth=1.5)
        ax.add_patch(storage)
        ax.text(x, y+0.1, emoji, ha='center', fontsize=16)
        ax.text(x, y-0.2, name, ha='center', fontsize=7.5)
        
        # Arrow from hub to storage
        arrow = FancyArrowPatch((5, 4.5), (x, y+0.35), arrowstyle='->', 
                               mutation_scale=12, lw=1.5, color='#424242')
        ax.add_patch(arrow)
    
    # AI Processing
    ai_y = 1.2
    ai_box = FancyBboxPatch((2, ai_y-0.4), 6, 0.9, boxstyle="round,pad=0.08",
                           edgecolor='#FF6F00', facecolor='#FFE0B2', linewidth=2)
    ax.add_patch(ai_box)
    ax.text(5, ai_y+0.2, '🤖 AI Intelligence Processing', ha='center', fontsize=11, fontweight='bold')
    ax.text(5, ai_y-0.15, 'Categorization | Pattern Recognition | Forecasting | Insight Generation', 
            ha='center', fontsize=8)
    
    # Bidirectional arrows
    for x in [1.5, 3.5, 5.5, 7.5]:
        arrow_down = FancyArrowPatch((x, storage_y-0.35), (x, ai_y+0.5), arrowstyle='->', 
                                     mutation_scale=12, lw=1.2, color='#1976D2')
        ax.add_patch(arrow_down)
        arrow_up = FancyArrowPatch((x+0.2, ai_y+0.5), (x+0.2, storage_y-0.35), arrowstyle='->', 
                                   mutation_scale=12, lw=1.2, color='#388E3C')
        ax.add_patch(arrow_up)
    
    # Legend
    legend_y = 0.2
    ax.text(1, legend_y, '→ Data Flow', fontsize=8, color='#1976D2')
    ax.text(3, legend_y, '→ AI Processing', fontsize=8, color='#388E3C')
    ax.text(5.5, legend_y, '→ User Interaction', fontsize=8, color='#6A1B9A')
    
    plt.tight_layout()
    plt.savefig('architecture/images/03_data_flow_diagram.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Generated: 03_data_flow_diagram.png")


def create_user_journey_flow():
    """Generate User Journey Flowchart"""
    fig, ax = plt.subplots(figsize=(14, 12))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12)
    ax.axis('off')
    
    ax.text(5, 11.5, 'User Journey & Interaction Flow', 
            ha='center', va='top', fontsize=18, fontweight='bold')
    
    # Journey stages
    stages = [
        ('Onboarding &\nProfile Setup', 5, 10, '#2196F3', '🎯'),
        ('Add Expenses\n(Multiple Methods)', 5, 8.5, '#4CAF50', '💰'),
        ('AI Auto-\nCategorization', 5, 7, '#FF9800', '🏷️'),
        ('Real-time\nInsights', 5, 5.5, '#9C27B0', '💡'),
        ('AI Analysis &\nRecommendations', 5, 4, '#F44336', '🤖'),
        ('Action &\nOptimization', 5, 2.5, '#00BCD4', '✅'),
        ('Continuous\nMonitoring', 5, 1, '#795548', '📊')
    ]
    
    for i, (name, x, y, color, emoji) in enumerate(stages):
        # Main box
        box = FancyBboxPatch((x-1, y-0.4), 2, 0.9, boxstyle="round,pad=0.1",
                            edgecolor=color, facecolor=color, alpha=0.3, linewidth=2.5)
        ax.add_patch(box)
        ax.text(x-0.7, y+0.1, emoji, ha='center', fontsize=22)
        ax.text(x+0.2, y+0.1, name, ha='center', fontsize=10, fontweight='bold')
        
        # Arrow to next stage
        if i < len(stages) - 1:
            arrow = FancyArrowPatch((x, y-0.4), (x, stages[i+1][2]+0.5),
                                   arrowstyle='->', mutation_scale=25, lw=2.5, color='#424242')
            ax.add_patch(arrow)
    
    # Side details
    details = [
        ('• Financial Profile\n• Income Details\n• Goals & Preferences', 8.2, 10, '#2196F3'),
        ('• Manual Entry\n• Voice Command\n• Bank Integration', 8.2, 8.5, '#4CAF50'),
        ('• NLP Processing\n• ML Classification\n• User Confirmation', 8.2, 7, '#FF9800'),
        ('• Budget Status\n• Spending Alerts\n• Quick Summary', 8.2, 5.5, '#9C27B0'),
        ('• Pattern Detection\n• Behavioral Insights\n• Personalized Tips', 8.2, 4, '#F44336'),
        ('• Apply Suggestions\n• Set Budgets\n• Track Goals', 8.2, 2.5, '#00BCD4'),
        ('• Health Score\n• Trend Analysis\n• Predictions', 8.2, 1, '#795548')
    ]
    
    for text, x, y, color in details:
        detail_box = FancyBboxPatch((x-0.7, y-0.35), 1.4, 0.8, boxstyle="round,pad=0.05",
                                   edgecolor=color, facecolor='white', linewidth=1, linestyle='--', alpha=0.7)
        ax.add_patch(detail_box)
        ax.text(x, y, text, ha='center', va='center', fontsize=7.5)
        
        # Connector
        ax.plot([6, x-0.7], [y, y], 'k--', lw=1, alpha=0.3)
    
    # Feedback loop
    feedback = FancyArrowPatch((6, 1), (6, 10), arrowstyle='<->', 
                              mutation_scale=20, lw=2.5, color='#E91E63', linestyle=':', alpha=0.7)
    ax.add_patch(feedback)
    ax.text(6.5, 5.5, 'Continuous\nLearning\nLoop', ha='center', 
            fontsize=9, color='#E91E63', fontweight='bold', rotation=-90)
    
    # AI Assistance badge
    ai_badge = Circle((1.5, 5.5), 0.8, color='#9C27B0', alpha=0.2)
    ax.add_patch(ai_badge)
    ax.text(1.5, 5.7, '🤖', ha='center', fontsize=30)
    ax.text(1.5, 5.2, 'AI Assistant\nAlways Active', ha='center', fontsize=8, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('architecture/images/04_user_journey_flow.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Generated: 04_user_journey_flow.png")


def create_ai_agent_architecture():
    """Generate Multi-Agent AI Architecture"""
    fig, ax = plt.subplots(figsize=(15, 11))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    ax.text(5, 9.7, 'Multi-Agent AI Architecture - Collaborative Intelligence', 
            ha='center', va='top', fontsize=18, fontweight='bold')
    
    # Orchestrator at center
    orchestrator = Circle((5, 7), 0.8, color='#6A1B9A', alpha=0.4, linewidth=3, edgecolor='#4A148C')
    ax.add_patch(orchestrator)
    ax.text(5, 7.2, '🎭', ha='center', fontsize=30)
    ax.text(5, 6.7, 'AI Orchestrator', ha='center', fontsize=10, fontweight='bold')
    ax.text(5, 6.4, '(LangChain)', ha='center', fontsize=8)
    
    # Agents around orchestrator
    agents = [
        ('Categorization\nAgent', 2, 8.5, '#2196F3', '🏷️', 
         'NLP | Rule Engine\nML Classifier'),
        ('Pattern\nAnalyzer', 2, 5.5, '#4CAF50', '🔍', 
         'Anomaly Detection\nTrend Analysis'),
        ('Forecasting\nAgent', 5, 4, '#FF9800', '📈', 
         'Time Series\nProphet/LSTM'),
        ('Insight\nGenerator', 8, 5.5, '#F44336', '💡', 
         'GPT-4 Integration\nContext Builder'),
        ('Financial\nAdvisor', 8, 8.5, '#00BCD4', '💼', 
         'Goal Optimization\nRisk Assessment'),
        ('Query\nEngine', 5, 9.5, '#9C27B0', '❓', 
         'NL Understanding\nContext Retrieval')
    ]
    
    for i, (name, x, y, color, emoji, desc) in enumerate(agents):
        # Agent circle
        agent = Circle((x, y), 0.6, color=color, alpha=0.3, linewidth=2.5, edgecolor=color)
        ax.add_patch(agent)
        ax.text(x, y+0.15, emoji, ha='center', fontsize=24)
        ax.text(x, y-0.2, name, ha='center', fontsize=9, fontweight='bold')
        
        # Description box
        desc_box = FancyBboxPatch((x-0.65, y-0.85), 1.3, 0.45, boxstyle="round,pad=0.05",
                                 edgecolor=color, facecolor='white', linewidth=1, linestyle='--', alpha=0.8)
        ax.add_patch(desc_box)
        ax.text(x, y-0.62, desc, ha='center', fontsize=6.5)
        
        # Connection to orchestrator
        arrow = FancyArrowPatch((x, y), (5, 7), arrowstyle='<->', 
                               mutation_scale=15, lw=2, color=color, alpha=0.6)
        ax.add_patch(arrow)
    
    # Communication channels
    ax.text(5, 2.5, 'Inter-Agent Communication Channels', 
            ha='center', fontsize=11, fontweight='bold', color='#1565C0')
    
    channels = [
        ('Message\nQueue', 2, 1.5, '#1976D2'),
        ('Shared\nMemory', 4, 1.5, '#1976D2'),
        ('Event\nBus', 6, 1.5, '#1976D2'),
        ('State\nManager', 8, 1.5, '#1976D2')
    ]
    
    for name, x, y, color in channels:
        channel = FancyBboxPatch((x-0.4, y-0.3), 0.8, 0.6, boxstyle="round,pad=0.05",
                                edgecolor=color, facecolor='#BBDEFB', linewidth=1.5)
        ax.add_patch(channel)
        ax.text(x, y, name, ha='center', va='center', fontsize=8)
    
    # Data sources
    data_y = 0.4
    ax.text(1.5, data_y, '📊 Data\nSources', ha='center', fontsize=7.5)
    ax.text(5, data_y, '🗄️ Vector\nDatabase', ha='center', fontsize=7.5)
    ax.text(8.5, data_y, '🔧 External\nAPIs', ha='center', fontsize=7.5)
    
    plt.tight_layout()
    plt.savefig('architecture/images/05_ai_agent_architecture.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Generated: 05_ai_agent_architecture.png")


def create_feature_components():
    """Generate Feature Components Diagram"""
    fig, ax = plt.subplots(figsize=(16, 11))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    ax.text(5, 9.7, 'Core Features & Components', 
            ha='center', va='top', fontsize=18, fontweight='bold')
    
    # Core features in grid
    features = [
        # Row 1
        ('Smart Expense\nCategorization', 1.5, 8, '#2196F3', 
         '• NLP Processing\n• Auto-classification\n• Learn from corrections'),
        ('Financial\nProfiling', 3.5, 8, '#4CAF50',
         '• Income tracking\n• Expense patterns\n• Risk appetite'),
        ('Pattern\nAnalysis', 5.5, 8, '#FF9800',
         '• Spending trends\n• Anomaly detection\n• Silent leaks'),
        ('Budget Health\nScore', 7.5, 8, '#9C27B0',
         '• 0-100 scoring\n• Factor analysis\n• Improvement tips'),
        
        # Row 2
        ('Predictive\nForecasting', 1.5, 5.5, '#F44336',
         '• Expense prediction\n• Budget warnings\n• Savings estimation'),
        ('AI Financial\nAdvisor', 3.5, 5.5, '#00BCD4',
         '• Personalized advice\n• Goal optimization\n• Action plans'),
        ('Natural Language\nQueries', 5.5, 5.5, '#E91E63',
         '• Ask questions\n• Get explanations\n• Context-aware'),
        ('Behavioral\nInsights', 7.5, 5.5, '#795548',
         '• Impulse tracking\n• Lifestyle creep\n• Spending triggers'),
        
        # Row 3
        ('Smart Alerts\n& Nudges', 1.5, 3, '#3F51B5',
         '• Budget warnings\n• Unused subscriptions\n• Saving opportunities'),
        ('Analytics\nDashboard', 3.5, 3, '#009688',
         '• Visual insights\n• Trend charts\n• Comparisons'),
        ('Goal\nTracking', 5.5, 3, '#FFC107',
         '• Savings goals\n• Progress tracking\n• Milestone alerts'),
        ('Export &\nReporting', 7.5, 3, '#607D8B',
         '• PDF reports\n• CSV export\n• Custom insights')
    ]
    
    for name, x, y, color, details in features:
        # Feature box
        box = FancyBboxPatch((x-0.7, y-0.6), 1.4, 1.3, boxstyle="round,pad=0.08",
                            edgecolor=color, facecolor=color, alpha=0.2, linewidth=2)
        ax.add_patch(box)
        ax.text(x, y+0.5, name, ha='center', fontsize=9, fontweight='bold')
        ax.text(x, y+0.05, details, ha='center', fontsize=7, va='top')
    
    # Supporting infrastructure
    infra_y = 1
    ax.text(5, infra_y+0.7, 'Supporting Infrastructure', 
            ha='center', fontsize=11, fontweight='bold', style='italic')
    
    infra = [
        ('🔒 Security\nEncryption', 1.5, infra_y),
        ('🔔 Notification\nService', 3, infra_y),
        ('📱 Multi-platform\nSync', 4.5, infra_y),
        ('🔄 Backup &\nRecovery', 6, infra_y),
        ('📊 Analytics\nEngine', 7.5, infra_y)
    ]
    
    for name, x, y in infra:
        infra_box = FancyBboxPatch((x-0.45, y-0.25), 0.9, 0.5, boxstyle="round,pad=0.05",
                                  edgecolor='#424242', facecolor='#EEEEEE', linewidth=1)
        ax.add_patch(infra_box)
        ax.text(x, y, name, ha='center', va='center', fontsize=7)
    
    # AI Badge
    ai_badge = Circle((9.2, 9.2), 0.4, color='#FF6F00', alpha=0.3, linewidth=2, edgecolor='#E65100')
    ax.add_patch(ai_badge)
    ax.text(9.2, 9.2, '🤖', ha='center', fontsize=25)
    ax.text(9.2, 8.7, 'AI-Powered', ha='center', fontsize=8, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('architecture/images/06_feature_components.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Generated: 06_feature_components.png")


def create_database_schema():
    """Generate Database Schema Diagram"""
    fig, ax = plt.subplots(figsize=(15, 12))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 11)
    ax.axis('off')
    
    ax.text(5, 10.7, 'Database Schema & Data Model', 
            ha='center', va='top', fontsize=18, fontweight='bold')
    
    # Tables
    tables = [
        ('Users', 1.5, 8.5, [
            'user_id (PK)',
            'email',
            'password_hash',
            'created_at',
            'last_login'
        ], '#2196F3'),
        
        ('Financial_Profiles', 1.5, 6, [
            'profile_id (PK)',
            'user_id (FK)',
            'monthly_income',
            'savings_goal',
            'risk_appetite',
            'lifestyle_type'
        ], '#4CAF50'),
        
        ('Expenses', 5, 8.5, [
            'expense_id (PK)',
            'user_id (FK)',
            'amount',
            'description',
            'category',
            'date',
            'payment_method'
        ], '#FF9800'),
        
        ('Categories', 5, 6, [
            'category_id (PK)',
            'name',
            'type',
            'ai_keywords[]',
            'parent_category'
        ], '#9C27B0'),
        
        ('AI_Insights', 8.5, 8.5, [
            'insight_id (PK)',
            'user_id (FK)',
            'type',
            'description',
            'confidence',
            'created_at',
            'is_read'
        ], '#F44336'),
        
        ('Budgets', 8.5, 6, [
            'budget_id (PK)',
            'user_id (FK)',
            'category_id (FK)',
            'amount',
            'period',
            'alert_threshold'
        ], '#00BCD4'),
        
        ('Predictions', 3.5, 3.5, [
            'prediction_id (PK)',
            'user_id (FK)',
            'month',
            'predicted_amount',
            'category',
            'confidence',
            'model_version'
        ], '#E91E63'),
        
        ('User_Feedback', 6.5, 3.5, [
            'feedback_id (PK)',
            'user_id (FK)',
            'expense_id (FK)',
            'corrected_category',
            'feedback_type',
            'timestamp'
        ], '#795548')
    ]
    
    for name, x, y, fields, color in tables:
        # Table box
        height = 0.15 * len(fields) + 0.4
        table_box = FancyBboxPatch((x-0.7, y-height), 1.4, height, 
                                   boxstyle="round,pad=0.05",
                                   edgecolor=color, facecolor=color, 
                                   alpha=0.15, linewidth=2)
        ax.add_patch(table_box)
        
        # Table header
        header = FancyBboxPatch((x-0.7, y-0.3), 1.4, 0.3, 
                               boxstyle="round,pad=0.05",
                               edgecolor=color, facecolor=color, 
                               alpha=0.5, linewidth=2)
        ax.add_patch(header)
        ax.text(x, y-0.15, name, ha='center', fontsize=10, fontweight='bold')
        
        # Fields
        field_y = y - 0.5
        for field in fields:
            ax.text(x-0.6, field_y, field, ha='left', fontsize=7.5, family='monospace')
            field_y -= 0.15
    
    # Relationships
    relationships = [
        ((1.5, 8.5), (1.5, 6.5), 'has'),
        ((2.2, 8.5), (4.3, 8.8), 'creates'),
        ((5.7, 8.5), (4.3, 6.5), 'belongs to'),
        ((5.7, 8.5), (8.5, 8.8), 'generates'),
        ((8.5, 6.5), (7.2, 6.3), 'tracks'),
        ((5, 8.0), (3.5, 4.0), 'predicts'),
        ((5, 7.8), (6.5, 4.0), 'learns from')
    ]
    
    for (x1, y1), (x2, y2), label in relationships:
        arrow = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='->', 
                               mutation_scale=15, lw=1.5, color='#424242', alpha=0.5)
        ax.add_patch(arrow)
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x, mid_y, label, ha='center', fontsize=7, 
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))
    
    # Indexes annotation
    ax.text(5, 1.5, '📌 Optimizations', ha='center', fontsize=11, fontweight='bold')
    ax.text(5, 1.1, 'Indexes on: user_id, date, category | Partitioning by month | Caching for frequent queries', 
            ha='center', fontsize=8)
    
    # Storage note
    storage_box = FancyBboxPatch((0.5, 0.2), 9, 0.6, boxstyle="round,pad=0.08",
                                edgecolor='#1976D2', facecolor='#E3F2FD', linewidth=1.5)
    ax.add_patch(storage_box)
    ax.text(5, 0.6, '🗄️ Storage Strategy', ha='center', fontsize=10, fontweight='bold')
    ax.text(5, 0.35, 'Primary: MongoDB (transactions, flexibility) | Relational: PostgreSQL (users, structured) | Cache: Redis (sessions, frequent) | Vector: Pinecone (embeddings)', 
            ha='center', fontsize=7.5)
    
    plt.tight_layout()
    plt.savefig('architecture/images/07_database_schema.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Generated: 07_database_schema.png")


def create_security_architecture():
    """Generate Security & Privacy Architecture"""
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    ax.text(5, 9.7, '🔒 Security & Privacy Architecture', 
            ha='center', va='top', fontsize=18, fontweight='bold')
    
    # Security layers (concentric)
    layers = [
        (5, 5, 4, '#F44336', 'Perimeter Security', 0.1),
        (5, 5, 3.2, '#FF9800', 'Application Security', 0.15),
        (5, 5, 2.4, '#FFC107', 'Data Security', 0.2),
        (5, 5, 1.6, '#4CAF50', 'AI Security', 0.25)
    ]
    
    for x, y, radius, color, label, alpha in layers:
        circle = Circle((x, y), radius, color=color, alpha=alpha, linewidth=2, edgecolor=color)
        ax.add_patch(circle)
    
    # Security measures
    measures = [
        ('Firewall &\nDDoS Protection', 5, 8.8, '#F44336'),
        ('API Rate\nLimiting', 1.2, 5, '#FF9800'),
        ('JWT\nAuthentication', 8.8, 5, '#FF9800'),
        ('End-to-End\nEncryption', 5, 6.5, '#FFC107'),
        ('Data\nAnonymization', 3.5, 3.5, '#4CAF50'),
        ('Model\nSecurity', 6.5, 3.5, '#4CAF50'),
        ('Secure\nCore', 5, 5, '#2196F3')
    ]
    
    for name, x, y, color in measures:
        measure_box = FancyBboxPatch((x-0.45, y-0.25), 0.9, 0.5, boxstyle="round,pad=0.05",
                                    edgecolor=color, facecolor='white', linewidth=2)
        ax.add_patch(measure_box)
        ax.text(x, y, name, ha='center', va='center', fontsize=8, fontweight='bold')
    
    # Security features details
    features_y = 1.5
    ax.text(5, features_y+0.8, 'Security Features & Compliance', 
            ha='center', fontsize=11, fontweight='bold')
    
    features = [
        ('🔐 Encryption\nAES-256 at rest\nTLS 1.3 in transit', 1.5, features_y),
        ('👤 Auth\nMulti-factor\nBiometric', 3, features_y),
        ('🔍 Audit\nFull logging\nAnomaly detection', 4.5, features_y),
        ('✅ Compliance\nGDPR ready\nSOC 2', 6, features_y),
        ('🛡️ Privacy\nData minimization\nUser control', 7.5, features_y)
    ]
    
    for name, x, y in features:
        feature_box = FancyBboxPatch((x-0.45, y-0.35), 0.9, 0.7, boxstyle="round,pad=0.05",
                                    edgecolor='#1976D2', facecolor='#BBDEFB', linewidth=1.5)
        ax.add_patch(feature_box)
        ax.text(x, y, name, ha='center', va='center', fontsize=7.5)
    
    # Threat protection
    threats_y = 0.3
    ax.text(5, threats_y, '🚫 Protected Against: SQL Injection | XSS | CSRF | Data Breach | Model Poisoning | Prompt Injection', 
            ha='center', fontsize=8, bbox=dict(boxstyle='round,pad=0.5', facecolor='#FFCDD2'))
    
    plt.tight_layout()
    plt.savefig('architecture/images/08_security_architecture.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Generated: 08_security_architecture.png")


if __name__ == "__main__":
    print("\n🎨 Generating Architecture Diagrams...\n")
    
    create_system_architecture()
    create_ai_processing_flow()
    create_data_flow_diagram()
    create_user_journey_flow()
    create_ai_agent_architecture()
    create_feature_components()
    create_database_schema()
    create_security_architecture()
    
    print("\n✅ All diagrams generated successfully!")
    print("📁 Location: architecture/images/")
    print("\nGenerated files:")
    print("  1. 01_system_architecture.png")
    print("  2. 02_ai_processing_flow.png")
    print("  3. 03_data_flow_diagram.png")
    print("  4. 04_user_journey_flow.png")
    print("  5. 05_ai_agent_architecture.png")
    print("  6. 06_feature_components.png")
    print("  7. 07_database_schema.png")
    print("  8. 08_security_architecture.png")
