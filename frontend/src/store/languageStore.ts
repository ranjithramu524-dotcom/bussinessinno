import { create } from 'zustand';

export interface LanguageOption {
  code: string;
  name: string;
  nativeName: string;
  script: string;
  region: string;
}

export const LANGUAGES: LanguageOption[] = [
  { code: 'en', name: 'English', nativeName: 'English', script: 'Latin', region: 'Pan-India & International' },
  { code: 'ta', name: 'Tamil', nativeName: 'தமிழ்', script: 'Tamil', region: 'Tamil Nadu & Puducherry' },
  { code: 'te', name: 'Telugu', nativeName: 'తెలుగు', script: 'Telugu', region: 'Andhra Pradesh & Telangana' },
  { code: 'hi', name: 'Hindi', nativeName: 'हिन्दी', script: 'Devanagari', region: 'North & Central India' },
  { code: 'kn', name: 'Kannada', nativeName: 'ಕನ್ನಡ', script: 'Kannada', region: 'Karnataka' },
  { code: 'ml', name: 'Malayalam', nativeName: 'മലയാളം', script: 'Malayalam', region: 'Kerala' },
];

interface LanguageState {
  currentLanguage: LanguageOption;
  setLanguage: (code: string) => void;
}

export const useLanguageStore = create<LanguageState>((set) => ({
  currentLanguage: LANGUAGES.find(l => l.code === (localStorage.getItem('ruralai_lang') || 'en')) || LANGUAGES[0],
  setLanguage: (code: string) => {
    const lang = LANGUAGES.find(l => l.code === code) || LANGUAGES[0];
    localStorage.setItem('ruralai_lang', code);
    set({ currentLanguage: lang });
  }
}));
