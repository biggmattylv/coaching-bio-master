/* CoachingBio Supabase Client & LocalStorage Fallback Engine */
const SUPABASE_URL = window.SUPABASE_URL || 'YOUR_SUPABASE_URL';
const SUPABASE_ANON_KEY = window.SUPABASE_ANON_KEY || 'YOUR_SUPABASE_ANON_KEY';
let supabaseClient = null;
if (window.supabase && SUPABASE_URL !== 'YOUR_SUPABASE_URL') {
    supabaseClient = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);
}
window.CoachingBioDB = {
    async getCard(slug) {
        if (supabaseClient) {
            const { data, error } = await supabaseClient.from('cards').select('*').eq('slug', slug).single();
            if (!error && data) return data;
        }
        const local = localStorage.getItem('cb_card_' + slug);
        if (local) return JSON.parse(local);
        return null;
    },
    async saveCard(slug, cardData) {
        if (supabaseClient) {
            const { data, error } = await supabaseClient.from('cards').upsert({ slug, ...cardData, updated_at: new Date() }, { onConflict: 'slug' });
            if (!error) return data;
        }
        localStorage.setItem('cb_card_' + slug, JSON.stringify(cardData));
        return cardData;
    },
    async uploadMedia(file, pathPrefix = 'uploads/') {
        if (supabaseClient && file) {
            const fileName = pathPrefix + Date.now() + '_' + file.name;
            const { data, error } = await supabaseClient.storage.from('coachingbio-media').upload(fileName, file);
            if (!error) {
                const { data: publicURL } = supabaseClient.storage.from('coachingbio-media').getPublicUrl(fileName);
                return publicURL.publicUrl;
            }
        }
        return URL.createObjectURL(file);
    }
};
