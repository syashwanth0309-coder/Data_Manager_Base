class ProductError(Exception):
    pass


class ProductNotFoundError(ProductError):
    pass


class InvalidPriceError(ProductError):
    pass


class InvalidProductTypeError(ProductError):
    pass
