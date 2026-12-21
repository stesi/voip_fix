import { patch } from "@web/core/utils/patch";
import { UserAgent } from "@voip/core/web/user_agent";

patch(UserAgent.prototype, {
    get sipJsUserAgentConfig() {
        const options = super.sipJsUserAgentConfig;
        if (this.voip.config.webSocketUrl?.includes("wss://")) {
            options.contactParams = { ...(options.contactParams || {}), transport: "wss" };
        }
        return options;
    },
});
