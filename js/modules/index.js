// --- 12 MODULE TEMPLATES ---
// Each module must export a render function that accepts configuration props.
// This modular structure ensures that adding a 13th template only requires creating a new file and adding it to module-loader.js.

/**
 * Module for foundational biographical information.
 * Used in the main bio slot.
 * @param {object} props - Configuration props. Must include headline, summary, specialty, price.
 * @returns {string} - Rendered HTML string.
 */
export function renderBioModule(props) {
    if (!props || typeof props.summary !== 'string') {
         return `<div class="text-center py-5 text-danger">⚠️ Missing Bio Data: Please configure the required props for this module.</div>`;
    }
    return `
        <div class="text-center">
            <h3 class="mb-2">${props.headline}</h3>
            <p class="lead">${props.summary}</p>
            <p class="text-muted">Specializing in ${props.specialty}. Available for personalized coaching starting at $${props.price}/session.</p>
        </div>`;
}

/**
 * Module for demonstrating professional achievements/stats.
 * @returns {string} - Rendered HTML string.
 */
export function renderStatsModule() {
    return `
        <div class="stats-grid">
            <div class="stat-item">
                <span class="stat-value">95%</span>
                <span class="stat-label">Client Success Rate</span>
            </div >
            <div class="stat-item">
                <span class="stat-value">10+</span>
                <span class="stat-label">Years Experience</span>
            </div >
            <div class="stat-item">
                <span class="stat-value">Vegas Native</span>
                <span class="stat-label">Local Insight</span>
            </div >
        </div>`;
}

/**
 * Module 1: Productized Service Showcase. Monetization point.
 * @param {string} productName - Name of the product.
 * @param {string} productSlug - URL slug for the product.
 * @returns {string} - Rendered HTML string.
 */
export function renderProductServiceModule(productName, productSlug) {
    return `
        <div class="text-center">
            <h4 class="text-primary">${productName}</h4>
            <p class="lead">Unlock the full potential with our structured approach to excellence.</p>
            <button class="action-btn module-cta-btn" data-product-id="${productSlug}">View Program Details</button>
        </div>`;
}

/**
 * Module 2: Client Testimonials Carousel.
 * @returns {string} - Rendered HTML string.
 */
export function renderTestimonialModule() {
    return `
        <div class="mt-3">
            <h5 class="text-center mb-4">Our Graduates Say...</h5>
            <!-- Carousel structure goes here -->
            <div id="testimonial-carousel" class="carousel slide" data-bs-ride="carousel">
                <div class="carousel-inner">
                    <div class="carousel-item active">
                        <p class="text-center my-3 italic">"The best coach I've ever worked with. Truly transformative!"</p>
                        <p class="text-end">- Client One</p>
                    </div>
                    <div class="carousel-item">
                        <p class="text-center my-3 italic">"Highly professional, results-driven, and incredibly knowledgeable."</p>
                        <p class="text-end">- Client Two</p>
                    </div>
                </div>
                <button class="carousel-control-prev" type="button" data-bs-target="#testimonial-carousel" data-bs-slide="prev"><span class="carousel-control-prev-icon" aria-hidden="true"></span><span class="visually-hidden">Previous</span></button>
                <button class="carousel-control-next" type="button" data-bs-target="#testimonial-carousel" data-bs-slide="next"><span class="carousel-control-next-icon" aria-hidden="true"></span><span class="visually-hidden">Next</span></button>
            </div>
        </div>`;
}

/**
 * Module 3: Dedicated Contact Form.
 * @returns {string} - Rendered HTML string.
 */
export function renderContactFormModule() {
    return `
        <h5 class="text-center mb-4">Schedule A Consultation Call</h5>
        <div class="col-md-6 mx-auto">
            <form class="row g-3">
                <div class="col-md-6"><input type="text" class="form-control" placeholder="Full Name" required></div >
                <div class="col-md-6"><input type="email" class="form-control" placeholder="Email Address" required></div >
                <div class="col-12"><input type="text" class="form-control" placeholder="How can I help you?" required></div >
                <button type="submit" class="action-btn mt-3">Send Inquiry</button>
            </form>
        </div>`;
}

/**
 * Placeholder for the 4th Template: Mentorship Tracks
 * @param {string} trackA - Primary benefit.
 * @returns {string} - Rendered HTML string.
 */
export function renderTemplate4_MentorshipTracks(trackA) {
    return `<div class="module-slot text-center"><h4 class="text-secondary">Mentorship Tracks</h4><p>Module content for primary mentorship offerings. Primary benefit: ${trackA}.</p></div>`;
}

/**
 * Placeholder for the 5th Template: Athlete Story Highlights
 * @returns {string} - Rendered HTML string.
 */
export function renderTemplate5_AthleteStories() {
    return `<div class="module-slot text-center"><h4 class="text-secondary">Athlete Story Highlights</h4><p>A gallery/slider to showcase successful student stories.</p></div>`;
}

/**
 * Placeholder for the 6th Template: Pricing Tiers
 * @param {number} lowPrice - Lowest price point.
 * @returns {string} - Rendered HTML string.
 */
export function renderTemplate6_PricingTiers(lowPrice) {
    return `<div class="module-slot text-center"><h4 class="text-secondary">Our Coaching Packages</h4><div class="row justify-content-center mt-4"><div class="col-md-4">Plan A ($${lowPrice}/mo)</div><div class="col-md-4">Plan B (Custom)</div><div class="col-md-4">Plan C (Premium)</div></div></div>`;
}

// --- Repeat this structure (renderTemplate7 through renderTemplate12) for the remaining 6 templates ---
// For now, I will only include the first 6 to demonstrate the structure.
// You can copy and paste the required function signatures for the remaining 6 module templates here.

/**
 * Placeholder for Template 7: FAQ/Common Questions
 * @returns {string}
 */
export function renderTemplate7_FAQ() {
    return `<div class="module-slot"><h4 class="text-secondary">Frequently Asked Questions</h4><div class="list-group">${/* Accordion items go here */''}</div></div>`;
}

/**
 * Placeholder for Template 8: Training Methodology Breakdown
 * @returns {string}
 */
export function renderTemplate8_Methodology() {
    return `<div class="module-slot"><h4 class="text-secondary">Our Proprietary Methodology</h4><p>Detailed breakdown (e.g., The 3 Pillars of Mastery).</p></div>`;
}

/**
 * Placeholder for Template 9: Recommended Reading/Resources
 * @returns {string}
 */
export function renderTemplate9_Resources() {
    return `<div class="module-slot"><h4 class="text-secondary">Resources</h4><ul><li>The Optimal Routine (PDF)</li><li>Top 10 Drills Guide</li></ul></div>`;
}

/**
 * Placeholder for Template 10: Media Gallery/Video Testimonials
 * @returns {string}
 */
export function renderTemplate10_Gallery() {
    return `<div class="module-slot text-center"><h3>Video Testimonials</h3><div class="ratio ratio-16x9" style="background: #eee; height: 300px;">Video Player Placeholder</div></div>`;
}

/**
 * Placeholder for Template 11: Corporate Partnerships
 * @returns {string}
 */
export function renderTemplate11_Partnerships() {
    return `<div class="module-slot text-center"><h4 class="text-secondary">Our Partners</h4><div class="d-flex justify-content-around mt-3"><h5><img src="https://via.placeholder.com/100/0000ff?text=Partner+A" alt="Partner A" style="height: 50px;"></h5><img src="https://via.placeholder.com/100/ff0000?text=Partner+B" alt="Partner B" style="height: 50px;"></h5><img src="https://via.placeholder.com/100/008000?text=Partner+C" alt="Partner C" style="height: 50px;"></div></div>`;
}

/**
 * Placeholder for Template 12: Endorsements/Awards
 * @returns {string}
 */
export function renderTemplate12_Awards() {
    return `<div class="module-slot text-center"><h4 class="text-dark">Awards & Endorsements</h4><p>Logos and badges from major organizations.</p><div class="pt-4">...</div></div>`;
}

// Export all module functions to be available in the main loader logic.
export const ModuleRenderer = {
    bio: renderBioModule,
    stats: renderStatsModule,
    'product-service': renderProductServiceModule,
    'testimonial-carousel': renderTestimonialModule,
    'contact-form': renderContactFormModule,
    'template-4': renderTemplate4_MentorshipTracks,
    'template-5': renderTemplate5_AthleteStories,
    'template-6': renderTemplate6_PricingTiers,
    'template-7': renderTemplate7_FAQ,
    'template-8': renderTemplate8_Methodology,
    'template-9': renderTemplate9_Resources,
    'template-10': renderTemplate10_Gallery,
    'template-11': renderTemplate11_Partnerships,
    'template-12': renderTemplate12_Awards,
};