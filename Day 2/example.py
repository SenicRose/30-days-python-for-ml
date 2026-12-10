import keyword

# ==========================================
# DAY 2: PYTHON KEYWORDS & IDENTIFIERS
# ==========================================

print("=" * 50)
print("PYTHON KEYWORDS & IDENTIFIERS DEMO")
print("=" * 50)

# Python Keywords
print(f"\nTotal hard keywords: {len(keyword.kwlist)}")
print("Hard Keywords:")
print(keyword.kwlist)

print("\nSoft Keywords:")
print(keyword.softkwlist)

# 20 Identifier Examples
identifiers = [
    "learning_rate",      # Valid
    "train_accuracy",     # Valid
    "model1",             # Valid
    "_hidden_layer",      # Valid
    "RANDOM_SEED",        # Valid
    "class_",             # Valid
    "coef_",              # Valid
    "NeuralNetwork",      # Valid
    "batch_size",         # Valid
    "feature_123",        # Valid

    "2nd_layer",          # Invalid
    "123model",           # Invalid
    "train-data",         # Invalid
    "learning rate",      # Invalid
    "class",              # Invalid
    "for",                # Invalid
    "while",              # Invalid
    "@model",             # Invalid
    "train$data",         # Invalid
    "import"              # Invalid
]

print("\n" + "=" * 50)
print("IDENTIFIER VALIDATION")
print("=" * 50)

for name in identifiers:
    is_valid = name.isidentifier() and not keyword.iskeyword(name)
    print(f"{name:<20} -> {is_valid}")

# ML Identifier Examples
print("\n" + "=" * 50)
print("ML IDENTIFIER EXAMPLES")
print("=" * 50)

ml_identifiers = [
    "learning_rate",
    "batch_size",
    "dropout_rate",
    "train_data",
    "test_data",
    "validation_data",
    "feature_matrix",
    "target_variable",
    "random_seed",
    "max_epochs",
    "train_accuracy",
    "validation_accuracy",
    "test_accuracy",
    "model_predictions",
    "confusion_matrix",
    "neural_network",
    "random_forest_model",
    "gradient_boost_model",
    "hidden_layer_size",
    "early_stopping_patience"
]

for item in ml_identifiers:
    print(item)

# Check Individual Identifiers
print("\n" + "=" * 50)
print("CUSTOM IDENTIFIER CHECK")
print("=" * 50)

test_names = ["learning_rate", "class", "batch_size", "2nd_layer"]

for name in test_names:
    if name.isidentifier() and not keyword.iskeyword(name):
        print(f"{name} is a VALID identifier")
    else:
        print(f"{name} is an INVALID identifier")



