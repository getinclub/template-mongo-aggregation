def run_aggregation(collection) -> list:
    """
    Executes an aggregation pipeline.
    
    Args:
        collection: A PyMongo collection object for 'orders'.
        
    Returns:
        list: A list of result dictionaries.
    """
    pipeline = [
        # TODO: Implement your aggregation pipeline
    ]
    
    return list(collection.aggregate(pipeline))

if __name__ == "__main__":
    print("Run pytest to test your logic!")
