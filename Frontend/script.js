async function loadProducts() {

    const response = await fetch("http://127.0.0.1:8000/products");

    const products = await response.json();

    const productList = document.getElementById("product-list");

   products.forEach(product => {

    productList.innerHTML += `
<div class="card">

    <div class="card-top">

        <span class="favorite">♡</span>

        <span class="badge">NEW</span>

    </div>

    <img src="${product.image}" alt="${product.name}">

    <div class="card-body">

        <h3>${product.name}</h3>

        <div class="rating">
            ⭐⭐⭐⭐⭐
            <span>(4.8)</span>
        </div>

        <p class="price">
            KSh ${product.price}
        </p>

        <button>Add to Cart</button>

    </div>

</div>
`;

});                                  

}

loadProducts();
