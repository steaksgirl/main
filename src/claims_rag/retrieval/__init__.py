# This type of init file is used to make the retriever module accessible when importing from the retrieval package. 
# It allows users to import the Retriever class directly from claims_rag.retrieval without needing to specify the 
# retriever submodule. Especially helpful for simplifying imports in larger projects where the retriever is a key 
# component of the retrieval package.
# Because the code inside __init__.py runs exactly once when the package is first loaded, it is the ideal place to 
# run configuration scripts, set up logging, or initialize package-level state and variables.
# If a user runs a wildcard import (e.g., from my_package import *), Python does not automatically import all underlying 
# modules. You can explicitly define an __all__ list inside your __init__.py to tell Python exactly what should be exposed.

# Not required, but distinguishes a formal package from a simple directory of scripts, and speeds up import resolution
# time.

from .retriever import Retriever

__all__ = ["Retriever"]
