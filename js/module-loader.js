// Ensure the module index is loaded before this script runs (dependency on main HTML file).

/**
 * Module Loader Script for CoachingBio Platform.
 * Handles rendering, toggling, and managing monetization for dynamic content slots.
 * This script relies on modern ES Modules structure.
 */

// Fetch the module definitions and expose them globally for this script's scope.
import { ModuleRenderer } from './modules/index.js';

document.addEventListener('DOMContentLoaded', () => {
    // --- 1. INITIALIZATION HANDLERS ---

    /**
     * Renders a module into a specified slot ID.
     * @param {string} moduleKey The key from ModuleRenderer (e.g., 'bio', 'stats').
     * @param {string} targetElementId The ID of the slot div to render into.
     * @param {object} props Dynamic properties to pass to the module renderer.
     */
    function renderModule(moduleKey, targetElementId, props = {}) {
        const moduleCreator = ModuleRenderer[moduleKey];
        const targetElement = document.getElementById(targetElementId);

        if (!moduleCreator || !targetElement) {
            console.error('Module or target not found:', moduleKey || targetElementId);
            return;
        }

        // --- AUTOMATION: MONETIZATION GATE CHECK ---
        // This simulates a payment or admin check.
        // If the module is flagged as monetizable and no premium props are passed, it's locked.
        const config = ModuleRenderer[moduleKey]; // Assuming we have a way to check meta-data
        if (moduleConfig && config.is_monetizable && !props.isPremium) { 
            targetElement.innerHTML = `
                <div class="text-center py-5 warning-box">
                    <i class="fas fa-lock fa-3x text-warning mb-3"></i>
                    <p class="lead">🔒 Upgrade Required: Access to ${config.title} is restricted.</p>
                    <button class="btn btn-sm btn-outline-warning">View Pricing</button>
                </div>`;
            targetElement.classList.add('active', 'border-warning');
            return;
        }
        // --- END AUTOMATION CHECK ---


        // 2. Render the module content
        try {
            // Pass the props object to the module function creator
            const contentHTML = moduleCreator(props); 
            targetElement.innerHTML = contentHTML;
            targetElement.classList.add('active');
        } catch (error) {
            targetElement.innerHTML = `<div class="text-danger">Error rendering "${moduleKey}": ${error.message}. Check console for details.</div>`;
            console.error(`Module Rendering Failed for ${moduleKey}:`, error);
        }
    }

    /**
     * Initializes the loading state for the entire page.
     */
    function initializeTemplates() {
        console.log("--- CoachingBio Module Loader Initialized ---");

        // --- 1. LOAD CORE DEFINITIVE MODULES (Startup Modules) ---
        
        // Load Bio (Module ID: bio)
        renderModule('bio', 'module-bio-intro', { 
            headline: 'David Thompson', 
            summary: 'Guiding high-level executives to peak performance through holistic coaching.', 
            specialty: 'Executive Leadership', 
            price: 499 
        });

        // Load Stats (Module ID: stats)
        renderModule('stats', 'stats-grid');


        // --- 2. SETUP SECONDARY MODULE TRIGGERS ---
        const togglers = document.querySelectorAll('.module-toggler');
        togglers.forEach(button => {
            const key = button.getAttribute('data-module-key');
            button.addEventListener('click', () => {
                const slot = document.querySelector('.module-slot.mt-4');
                
                // Simple content replacement for demonstration
                if (moduleRegistry[key]) {
                    console.log(`[MODULE LOAD]: Attempting to load ${moduleRegistry[key].title}`);
                    // Here we would pass the slot/container ID and the module key to the renderer.
                    const moduleCreator = ModuleRenderer[key];
                    const props = {}; // Can pass props based on button content
                    
                    try {
                        const newHTML = moduleCreator(props);
                        // Replace the entire secondary row content with the new module
                        slot.innerHTML = newHTML;
                        slot.classList.add('active', 'border-primary');
                    } catch (e) {
                        slot.innerHTML = `<div class="text-danger">Failed to load module ${key}. Error: ${e.message}</div>`;
                    }
                }
            });
        });
    }
    
    // Execute the initialization
    initializeTemplates();
});