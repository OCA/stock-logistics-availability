Add Product variant free quantity in Product form view and add the same
on Product templates.

In Odoo 20.0, the core computes the free quantity of a product template as
the sum of its active variants, so archived variants are no longer counted.
The module keeps the smart buttons, the kanban and template list free
quantity, shown for storable products only, and adds searching on the template
free quantity. The free quantity column of the product variant list is no
longer added, as the core `sale` module already provides it.
