from Interview import InterviewSimulator 

def main(): 
    """Program utama""" 
    simulator = InterviewSimulator() 
    print("\n" + "="*70) 
    print(" " * 15 + "SISTEM SIMULASI INTERVIEW AI") 
    print("="*70) 
    
    while True: 
        print("\n" + "─"*70) 
        print("MENU UTAMA") 
        print("─"*70) 
        print("1. Mulai Interview Baru") 
        print("2. Lihat Riwayat Interview") 
        print("3. Lihat Detail Interview") 
        print("4. Lihat Statistik") 
        print("5. Bandingkan Interview") 
        print("6. Keluar") 
        print("─"*70) 
        
        choice = input("\nPilih menu (1-6): ").strip() 
        
        if choice == '1': 
            print("\n" + "="*70) 
            print("POSISI YANG TERSEDIA:") 
            print("="*70) 
            
            # Asumsi: question_bank sudah ada di InterviewSimulator
            positions = list(simulator.question_bank.keys()) 
            
            for idx, pos in enumerate(positions, 1): 
                print(f"{idx}. {pos.replace('_', ' ').title()}") 
            
            pos_choice = input(f"\nPilih posisi (1-{len(positions)}): ").strip() 
            
            try:
                position = positions[int(pos_choice) - 1] 
            except: 
                print("Pilihan tidak valid. Menggunakan Software Engineer sebagai default.")
                position = 'software_engineer'
                
            candidate_name = input("Masukkan nama kandidat: ").strip() 
            if not candidate_name: 
                candidate_name = "Anonim"
                
            print("\n" + "="*70) 
            print(f"PETUNJUK:") 
            print(f"- Jawab setiap pertanyaan dengan detail dan spesifik") 
            print(f"- Gunakan contoh konkret dari pengalaman Anda") 
            print(f"- Jelaskan dengan jelas dan terstruktur") 
            print(f"- Tunjukkan pengetahuan teknis yang relevan") 
            print("="*70) 
            
            input("\nTekan ENTER untuk memulai interview...") 
            simulator.start_interview(candidate_name, position) 
            
        elif choice == '2': 
            simulator.show_history() 
            
        elif choice == '3': 
            simulator.show_history() 
            if simulator.history: 
                try:
                    idx = int(input("\nMasukkan nomor interview yang ingin dilihat: ").strip()) 
                    simulator.show_detailed_history(idx) 
                except: 
                    print("Input tidak valid.") 
                    
        elif choice == '4': 
            simulator.get_statistics() 
            
        elif choice == '5': 
            simulator.compare_interviews() 
            
        elif choice == '6': 
            print("\n" + "="*70) 
            print(" " * 10 + "Terima kasih telah menggunakan sistem ini! 👋") 
            print("="*70 + "\n") 
            break 
            
        else: 
            print("\nPilihan tidak valid. Silakan coba lagi.") 

if __name__ == "__main__": 
    main()