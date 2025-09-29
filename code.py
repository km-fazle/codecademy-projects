class Node():
  def __init__(self, value, link_node = None):
    self.value = value
    self.link_node = link_node

  def get_value(self):
    return self.value

  def get_link_node(self):
    return self.link_node

  def set_link_node(self, link_node):
    self.link_node = link_node

  

company_a = Node("Company A: Tech Innovators")
company_b = Node("Company B: Retail Giants")
company_c = Node("Company C: Financial Experts")


company_a.set_link_node(company_b)
company_b.set_link_node(company_c)


company_a.get_link_node()
company_a.get_value()

company_b_info = company_a.get_link_node().get_value()
print(company_b_info)


company_b.set_link_node(company_c)

company_b.get_link_node()
company_b.get_value()

company_c_info = company_b.get_link_node().get_value()
print(company_c_info)



company_c_info_from_a = company_a.get_link_node().get_link_node().get_value()
print(company_c_info_from_a)




