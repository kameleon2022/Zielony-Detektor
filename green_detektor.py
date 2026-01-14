# ========== IMPORTS ==========
import random
import matplotlib.pyplot as plt
import numpy as np
from IPython.display import display, clear_output
import time

# ========== KOLORY POJEMNIKÓW (POPRAWNE) ==========
KOLORY_POJEMNIKOW = {
    'plastik': ('ŻÓŁTY', '🟡'),
    'papier': ('NIEBIESKI', '🔵'),
    'szklo': ('ZIELONY/BIALY', '🟢⚪'),
    'metal': ('ŻÓŁTY', '🟡'),
    'inne': ('CZARNY', '⚫')
}

CIEKAWOSTKI = {
    'plastik': 'Butelka PET rozkłada się ok. 500 lat!',
    'papier': 'Recykling 1 tony papieru oszczędza 17 drzew.',
    'szklo': 'Szkło można przetwarzać nieskończoną ilość razy.',
    'metal': 'Puszka aluminiowa może być przetworzona w 60 dni.',
    'inne': 'Wiele odpadów wymaga specjalnego przetworzenia.'
}

# ========== SYMULACJA AI (PROSTA) ==========
class SimpleWasteAI:
    def __init__(self):
        self.categories = ['plastik', 'papier', 'szklo', 'metal', 'inne']
        self.accuracy = 0.75  # 75% poprawności
    
    def predict(self, true_category):
        """Symulacja predykcji AI"""
        if random.random() < self.accuracy:
            # Poprawna odpowiedź
            predicted = true_category
            confidence = random.uniform(0.7, 0.95)
        else:
            # Błędna odpowiedź - wybierz inną kategorię
            wrong_categories = [c for c in self.categories if c != true_category]
            predicted = random.choice(wrong_categories)
            confidence = random.uniform(0.6, 0.85)
        
        # Generuj prawdopodobieństwa dla wszystkich kategorii
        probs = {}
        for cat in self.categories:
            if cat == predicted:
                probs[cat] = confidence
            else:
                probs[cat] = (1 - confidence) / (len(self.categories) - 1)
        
        return predicted, probs, confidence * 100

# ========== FUNKCJA DO TESTU AI ==========
def run_single_test(test_num, ai_model):
    """Przeprowadza pojedynczy test AI"""
    # Losowa prawdziwa kategoria
    true_category = random.choice(ai_model.categories)
    
    # Predykcja AI
    predicted, probs, confidence = ai_model.predict(true_category)
    
    # Wyświetl wynik
    print(f"\n{'='*60}")
    print(f"TEST {test_num}: AI WASTE DETECTOR")
    print(f"{'='*60}")
    
    # Prawdziwa kategoria i pojemnik
    print(f"\nAnalizowany obraz")
    print(f"Prawdziwa kategoria: {true_category.upper()}")
    kolor_nazwa, kolor_emoji = KOLORY_POJEMNIKOW[true_category]
    print(f"{kolor_emoji} {kolor_nazwa} pojemnik")
    
    # Wynik AI
    is_correct = predicted == true_category
    if is_correct:
        print(f"\n✅ AI: {predicted.upper()}")
    else:
        print(f"\n❌ AI: {predicted.upper()} (powinno: {true_category.upper()})")
    
    print(f"Pewność: {confidence:.1f}%")
    
    # Wykres prawdopodobieństw
    fig, ax = plt.subplots(figsize=(10, 5))
    
    categories = list(probs.keys())
    probabilities = list(probs.values())
    colors = ['#FF5722', '#4CAF50', '#2196F3', '#FFC107', '#9E9E9E']
    
    bars = ax.barh(categories, probabilities, color=colors)
    
    # Podpisy
    for bar, prob in zip(bars, probabilities):
        width = bar.get_width()
        ax.text(width + 0.01, bar.get_y() + bar.get_height()/2, 
                f'{prob:.1%}', va='center')
    
    ax.set_xlim(0, 1)
    ax.set_xlabel('Prawdopodobieństwo')
    ax.set_title(f'Rozkład prawdopodobieństw AI')
    
    # Dodaj ciekawostkę
    ax.text(0.5, -0.15, CIEKAWOSTKI[true_category], 
           fontsize=10, ha='center', style='italic',
           bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.3),
           transform=ax.transAxes)
    
    # Wynik
    result_text = "POPRAWNY" if is_correct else "BŁĘDNY"
    result_color = "green" if is_correct else "red"
    ax.text(0.5, -0.25, f'WYNIK: {result_text}', 
           fontsize=12, ha='center', weight='bold', color=result_color,
           transform=ax.transAxes)
    
    plt.tight_layout()
    plt.show()
    
    # Wskazówka
    wskazowki = {
        'plastik': 'Zgnieć butelkę przed wyrzuceniem',
        'papier': 'Usuń zszywki i spinacze',
        'szklo': 'Nie tłucz szkła',
        'metal': 'Opróżnij i zgnieć opakowanie',
        'inne': 'Sprawdź lokalne zasady segregacji'
    }
    
    print(f"\n💡 Wskazówka: {wskazowki[true_category]}")
    print(f"{'='*60}")
    
    return is_correct

# ========== TRYB EDUKACYJNY ==========
def display_education_mode():
    """Wyświetla informacje o segregacji"""
    print("\n" + "="*60)
    print("TRYB EDUKACYJNY - JAK SEGREGOWAĆ ODPADY")
    print("="*60)
    
    for kategoria, (kolor, emoji) in KOLORY_POJEMNIKOW.items():
        print(f"\n{kategoria.upper()}:")
        print(f"  {emoji} {kolor} pojemnik")
        print(f"  💡 {CIEKAWOSTKI[kategoria]}")
        print(f"  Przykłady: ", end="")
        
        przyklady = {
            'plastik': 'butelki PET, folie, opakowania',
            'papier': 'gazety, kartony, książki (bez okładek)',
            'szklo': 'słoiki, butelki, szyby',
            'metal': 'puszki, folie aluminiowe, kapsle',
            'inne': 'resztki jedzenia, tekstylia, odpady zmieszane'
        }
        
        print(przyklady[kategoria])
    
    print(f"\n{'='*60}")
    print("💡 Pamiętaj: Zawsze sprawdź zasady swojej gminy!")
    print("="*60)

# ========== STATYSTYKI ==========
def display_statistics(results):
    """Wyświetla statystyki testów"""
    if not results:
        print("\nBrak danych statystycznych. Najpierw przeprowadź testy!")
        return
    
    total = len(results)
    correct = sum(results)
    accuracy = correct / total * 100
    
    print("\n" + "="*60)
    print("STATYSTYKI AI")
    print("="*60)
    
    print(f"\n📊 Wyniki {total} testów:")
    print(f"   ✅ Poprawne: {correct}")
    print(f"   ❌ Błędne: {total - correct}")
    print(f"   📈 Dokładność: {accuracy:.1f}%")
    
    # Prosty wykres
    fig, ax = plt.subplots(figsize=(8, 4))
    
    labels = ['Poprawne', 'Błędne']
    values = [correct, total - correct]
    colors = ['#4CAF50', '#F44336']
    
    bars = ax.bar(labels, values, color=colors)
    
    for bar, value in zip(bars, values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, height + 0.1,
                f'{value}', ha='center')
    
    ax.set_ylabel('Liczba testów')
    ax.set_title(f'Dokładność AI: {accuracy:.1f}%')
    plt.tight_layout()
    plt.show()
    
    print(f"\n{'='*60}")

# ========== GŁÓWNA PĘTLA PROGRAMU ==========
def main():
    """Główna funkcja programu"""
    ai = SimpleWasteAI()
    test_results = []
    
    while True:
        print("\n" + "="*60)
        print("AI WASTE DETECTOR - SYSTEM SEGREGACJI ODPADÓW")
        print("="*60)
        print("\nWybierz tryb:")
        print("1. Przeprowadź test AI (1 obraz)")
        print("2. Przeprowadź serię testów")
        print("3. Tryb edukacyjny (kolory pojemników)")
        print("4. Statystyki")
        print("5. Wyjście")
        
        try:
            choice = int(input("\nTwój wybór (1-5): "))
        except:
            print("Wprowadź liczbę od 1 do 5!")
            continue
        
        if choice == 1:
            # Pojedynczy test
            result = run_single_test(len(test_results) + 1, ai)
            test_results.append(result)
            input("\nNaciśnij Enter, aby kontynuować...")
            
        elif choice == 2:
            # Seria testów
            try:
                num_tests = int(input("Ile testów przeprowadzić? "))
                for i in range(num_tests):
                    clear_output(wait=True)
                    result = run_single_test(len(test_results) + 1, ai)
                    test_results.append(result)
                    if i < num_tests - 1:
                        time.sleep(2)  # Pauza między testami
            except:
                print("Nieprawidłowa liczba!")
                
        elif choice == 3:
            # Tryb edukacyjny
            display_education_mode()
            input("\nNaciśnij Enter, aby kontynuować...")
            
        elif choice == 4:
            # Statystyki
            display_statistics(test_results)
            input("\nNaciśnij Enter, aby kontynuować...")
            
        elif choice == 5:
            print("\nDziękujemy za korzystanie z AI Waste Detector!")
            print("♻️ Segreguj odpowiedzialnie! ♻️")
            break
            
        else:
            print("Nieprawidłowy wybór. Wybierz 1-5.")

# ========== URUCHOMIENIE PROGRAMU ==========
if __name__ == "__main__":
    main()