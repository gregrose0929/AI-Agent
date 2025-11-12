import dotenv from "dotenv";
dotenv.config();
export default async function getChatKitSessionToken(
deviceId: string
): Promise<string> {
const response = await fetch("https://api.openai.com/v1/chatkit/sessions", {
    method: "POST",
    headers: {
    "Content-Type": "application/json",
    "OpenAI-Beta": "chatkit_beta=v1",
    Authorization: "Bearer " + process.env.OPENAI_API_KEY,
    },
    body: JSON.stringify({
    workflow: { id: "wf_68fd2be2e6c081909ac7c3097bf1dca7003c9b99e4734184" },
    user: deviceId,
    }),
});

const { client_secret } = await response.json();

return client_secret;
}
