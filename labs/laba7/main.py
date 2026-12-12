from sqlalchemy import create_engine, Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship, declarative_base, sessionmaker

Base = declarative_base()

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    products = relationship("Product", back_populates="category", cascade="all, delete-orphan")

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    category = relationship("Category", back_populates="products")

engine = create_engine("postgresql+psycopg2://postgres:postgres@localhost/postgres")
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

electronics = Category(name="Электроника")
accessories = Category(name="Аксессуары")
keyboard = Product(name="Клавиатура", price=3500, category=electronics)
mouse = Product(name="Мышь", price=1500, category=electronics)
session.add_all([electronics, accessories, keyboard, mouse])
session.commit()

category_from_db = session.query(Category).filter_by(id=electronics.id).first()
for product in category_from_db.products:
    print(category_from_db.name, product.name, product.price)

mouse.category = accessories
session.commit()

session.delete(category_from_db)
session.commit()

session.delete(accessories)
session.commit()
session.close()
