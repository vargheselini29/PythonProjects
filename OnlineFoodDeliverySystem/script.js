let cart = {};

function addToCart(food, price)
{
    if(cart[food])
    {
        cart[food].quantity++;
    }
    else
    {
        cart[food] = {
            price: price,
            quantity: 1
        };
    }

    displayCart();
}

function displayCart()
{
    let cartContainer =
        document.getElementById("cart-items");

    cartContainer.innerHTML = "";

    let total = 0;

    for(let item in cart)
    {
        let qty = cart[item].quantity;
        let price = cart[item].price;

        total += qty * price;

        cartContainer.innerHTML += `
        <div class="cart-item">
        
            <span>${item}</span>

            <div>
                <button onclick="decreaseItem('${item}')">-</button> 

                <span>${qty}</span>

                <button onclick="increaseItem('${item}')">+</button>
            </div>

            <span>₹${qty * price}</span>
        </div>
        `;
    }

    document.getElementById("total").innerText = total;

    if(Object.keys(cart).length === 0)
    {
        cartContainer.innerHTML =
            "<p>No items selected.</p>";
    }
}

function increaseItem(item)
{
    cart[item].quantity++;
    displayCart();
}

function decreaseItem(item)
{
    cart[item].quantity--;

    if(cart[item].quantity === 0)
    {
        delete cart[item];
    }

    displayCart();
}
function searchFood()
{
    let input =
        document.getElementById("searchInput")
                .value.toLowerCase();

    let cards =
        document.querySelectorAll(".card");
    let found = false    

    cards.forEach(function(card)
    {
        let foodName =
            card.querySelector("h3")
                .innerText
                .toLowerCase();

        if(foodName.includes(input))
        {
            card.style.display = "";
            found=true
        }
        else
        {
            card.style.display = "none";//hiding the card
        }
    });

        let msg =
        document.getElementById("not-found");
        let cartSection = document.getElementById("cart-section");

    if(!found && input.length>=4)
    {
        msg.style.display = "block";
        cartSection.style.display = "none";

    }
    else
    {
        msg.style.display = "none";
        cartSection.style.display = "block";

    }
}

function placeOrder()
{
    if(Object.keys(cart).length === 0)
    {
        alert("Your cart is empty!");
        return;
    }
//creating order details    
    let message = "Order Details\n\n";
    let total = 0;

    for(let item in cart)
    {
        let qty = cart[item].quantity;
        let price = cart[item].price;

        total += qty * price;

        message +=
            `${item} x ${qty} = ₹${qty*price}\n`;
    }

    message += `\nTotal = ₹${total}`;

    alert(message);

    alert("🎉 Order Placed Successfully!");
//clearing the cart
    cart = {};

    displayCart();
}