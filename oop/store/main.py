from classes import CarrinhoCompra,Produto

carrinho = CarrinhoCompra()

p1 = Produto('iphone',1000)
p2 = Produto('camiseta',50)
p3 = Produto('caneca',15)

carrinho.inserir_produtos(p1)
carrinho.inserir_produtos(p2)
carrinho.inserir_produtos(p3)
carrinho.listar_produtos()
print(f'Total a pagar : {carrinho.soma_total()}')