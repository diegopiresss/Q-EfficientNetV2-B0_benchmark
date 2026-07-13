import os
import shutil
import random

image_category = ["AnnualCrop",
                      "Forest",
                      "HerbaceousVegetation",
                      "Highway",
                      "Industrial",
                      "Pasture",
                      "PermanentCrop",
                      "Residential",
                      "River",
                      "Sealake"]

os.chdir("EuroSAT_MS")

def organize_images(train_size, valid_size, subset_fraction=1.0, seed = 42):

    random.seed(seed)
    if not os.path.isdir("train"):
        os.mkdir('train')
        os.mkdir('test')
        os.mkdir('valid')
        
    for category in image_category:
        if not os.path.isdir(f'train/{category}'):
            os.mkdir(f"train/{category}")
            os.mkdir(f"valid/{category}")
            os.mkdir(f"test/{category}")

        available_images = os.listdir(f'data/{category}')
        
        subset_size = int(len(available_images) * subset_fraction)
        selected_images = random.sample(available_images, subset_size)

        train_count = int(subset_size * train_size)
        valid_count = int(subset_size * valid_size)
        
        train_samples = selected_images[:train_count]
        valid_samples = selected_images[train_count : train_count + valid_count]
        test_samples  = selected_images[train_count + valid_count :] 

        for image in train_samples:
            shutil.move(f'data/{category}/{image}', f'train/{category}')
        for image in valid_samples:
            shutil.move(f'data/{category}/{image}', f'valid/{category}')
        for image in test_samples:
            shutil.move(f'data/{category}/{image}', f'test/{category}')

def fix_images():
    for tipo in image_category:

        train_move_samples = os.listdir(f'train/{tipo}')
        for i in train_move_samples:
            shutil.move(f"train/{tipo}/{i}", f"data/{tipo}")

        valid_move_samples = os.listdir(f'valid/{tipo}')
        for j in valid_move_samples:
            shutil.move(f"valid/{tipo}/{j}", f"data/{tipo}")

        test_move_samples = os.listdir(f'test/{tipo}')
        for k in test_move_samples:
            shutil.move(f"test/{tipo}/{k}", f"data/{tipo}")
    
#fix_images()
#organize_images(0.8,0.1,0.5, seed = 42)


def organize_images_sanitized(train_size, valid_size, subset_fraction=1.0, seed=42):
    random.seed(seed)
    
    dirs = ['train', 'valid', 'test']
    for d in dirs:
        if not os.path.isdir(d):
            os.mkdir(d)
            
    for category in image_category:
        for d in dirs:
            path = f"{d}/{category}"
            if not os.path.isdir(path):
                os.mkdir(path)

        # 1. Lista bruta
        raw_images = os.listdir(f'data/{category}')
        
        # 2. Camada de Sanitização: Ignora arquivos ocultos/sistema e garante apenas imagens
        valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp','.tif')
        clean_images = [img for img in raw_images if not img.startswith('.') and img.lower().endswith(valid_extensions)]
        
        # 3. Ordenação Absoluta: Força minúsculo para unificar o comportamento Linux/Windows
        available_images = sorted(clean_images, key=str.lower)
        
        subset_size = int(len(available_images) * subset_fraction)
        selected_images = random.sample(available_images, subset_size)

        train_count = int(subset_size * train_size)
        valid_count = int(subset_size * valid_size)
        
        train_samples = selected_images[:train_count]
        valid_samples = selected_images[train_count : train_count + valid_count]
        test_samples  = selected_images[train_count + valid_count :] 

        for image in train_samples:
            shutil.copy(f'data/{category}/{image}', f'train/{category}')
        for image in valid_samples:
            shutil.copy(f'data/{category}/{image}', f'valid/{category}')
        for image in test_samples:
            shutil.copy(f'data/{category}/{image}', f'test/{category}')

def generate_independent_test_sets(train_size=0.8, valid_size=0.1, seed=42):
    """
    Cria pastas de teste independentes (test_10, test_25, test_50) 
    copiando as imagens espelhadas do comportamento da função original.
    """
    random.seed(seed)
    
    proportions = [0.10, 0.25, 0.50,1]
    valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tif')
    
    # 1. Criação das pastas de teste para cada cenário
    for prop in proportions:
        prop_int = int(prop * 100)
        test_dir = f"test_{prop_int}"
        
        if not os.path.isdir(test_dir):
            os.mkdir(test_dir)
            
        for category in image_category:
            path = f"{test_dir}/{category}"
            if not os.path.isdir(path):
                os.mkdir(path)

    # 2. Simulação exata da amostragem por categoria
    for category in image_category:
        raw_images = os.listdir(f'data/{category}')
        
        # Sanitização e ordenação idênticas ao seu código de treino
        clean_images = [img for img in raw_images if not img.startswith('.') and img.lower().endswith(valid_extensions)]
        available_images = sorted(clean_images, key=str.lower)
        
        # Geração dos subconjuntos para cada proporção
        for prop in proportions:
            prop_int = int(prop * 100)
            dest_test_dir = f"test_{prop_int}/{category}"
            
            # Recria o estado do gerador de número aleatório para esta proporção
            # garantindo que o sample selecione exatamente as mesmas imagens do seu treino
            random.seed(seed)
            
            subset_size = int(len(available_images) * prop)
            selected_images = random.sample(available_images, subset_size)
            
            # Cálculo dos índices de corte originais
            train_count = int(subset_size * train_size)
            valid_count = int(subset_size * valid_size)
            
            # Separação estrita do Teste
            test_samples = selected_images[train_count + valid_count :]
            
            # Copia os arquivos (preserva a pasta 'data' original intacta)
            for image in test_samples:
                shutil.copy(f'data/{category}/{image}', f'{dest_test_dir}/{image}')
                
    print("Pastas test_10, test_25 e test_50 geradas com sucesso via cópia.")

# Execução da função criada
generate_independent_test_sets(train_size=0.8, valid_size=0.1, seed=42)
#organize_images_sanitized(0.8,0.1,0.37, seed = 42)
