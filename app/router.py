from semantic_router import SemanticRouter
from semantic_router.route import Route
from semantic_router.encoders import HuggingFaceEncoder


# Encoder
encoder = HuggingFaceEncoder(
    name="sentence-transformers/all-MiniLM-L6-v2"
)

routes = [
    Route(
        name="faq",
        utterances=[
        "What is the return policy of the products?",
        "Do I get discount with the HDFC credit card?",
        "How can I track my order",
        "What payment methods are accepted?",
        "How long does it takes to process a refund"
        ],
        score_threshold=0.1
    ),
    Route(
        name="sql",
        utterances=[
        "I want to buy nike shoes that have 50% discount",
        "Are there any shoes under Rs. 3000?",
        "Do you have funeral shoes in size 9?",
        "Are there any Puma shoes on sale?",
        "What is the price of puma runnong shoes"
        ],
        score_threshold=0.1
    )
]


router = SemanticRouter(
    encoder=encoder
)

router.add(routes)

if __name__ == "__main__":
    route = router("Pink Puma shoes in price range 5000 to 1000")
    print(route.name)