from infra.obsidian.enum.templates                            import Templates

from ..template.classes.template_info_builder     import TemplateInfoBuilder
from ..template.classes.template_purchase_builder import TemplatePurchaseBuilder
from ..template.classes.template_box_builder      import TemplateBoxBuilder
from ..template.classes.template_ship_builder     import TemplateShipBuilder
from ..template.classes.template_tax_builder      import TemplateTaxBuilder

class TemplateFactory:
    def create(self, template_model, description, data):

        template_description = None

        try:
            template_model = Templates[template_model.upper()]
        except KeyError:
            raise ValueError("Invalid 'template model' value")

        if template_model   == Templates.INFO:
            template_description = TemplateInfoBuilder()

        elif template_model == Templates.PURCHASE:
            template_description = TemplatePurchaseBuilder()

        elif template_model == Templates.BOX:
            template_description = TemplateBoxBuilder()

        elif template_model == Templates.SHIP:
            template_description = TemplateShipBuilder()

        elif template_model == Templates.TAX:
            template_description = TemplateTaxBuilder()

        template_description = (
            template_description
            .setTemplate(data)
            .setDescription(description)
            .build()
        )

        return template_description
