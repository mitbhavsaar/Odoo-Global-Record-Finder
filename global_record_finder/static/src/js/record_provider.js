import { _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";

const commandCategoryRegistry = registry.category("command_categories");
// Adding a new category for records with a sequence after apps and menu_items
commandCategoryRegistry.add("records", { namespace: "/" }, { sequence: 30 });

const commandProviderRegistry = registry.category("command_provider");

commandProviderRegistry.add("global_record_finder", {
    namespace: "/",
    async provide(env, options) {
        const searchValue = options.searchValue ? options.searchValue.trim() : "";
        if (!searchValue || searchValue.length < 3) {
            return [];
        }

        try {
            const records = await rpc("/web/dataset/call_kw/global.record.finder/search_records", {
                model: "global.record.finder",
                method: "search_records",
                args: [searchValue],
                kwargs: {},
            });

            if (!records || !Array.isArray(records)) {
                return [];
            }

            return records.map((record) => ({
                name: `${record.category_label}: ${record.name}`,
                category: "records",
                action() {
                    env.services.action.doAction({
                        type: "ir.actions.act_window",
                        res_model: record.model,
                        res_id: record.id,
                        views: [[false, "form"]],
                        target: "current",
                    });
                },
            }));
        } catch (error) {
            console.error("Global Record Finder Error:", error);
            return [];
        }
    },
});
