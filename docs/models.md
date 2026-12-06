# 模型下载清单

总计约 **35 GB**。全部来自 ModelScope（国内直连速度快）；也可以换用 HuggingFace 上的
同源仓库。下载后按「放置目录」放到 `<ComfyUI>/models/` 下。

## 文生图（Z-Image Turbo）

| 文件 | 放置目录 | 大小 | 下载 |
|---|---|---|---|
| z_image_turbo_int8_convrot.safetensors | diffusion_models/ | 6.20 GB | [ModelScope](https://modelscope.cn/models/Comfy-Org/z_image_turbo/resolve/master/split_files/diffusion_models/z_image_turbo_int8_convrot.safetensors) |
| qwen_3_4b_fp8_mixed.safetensors | text_encoders/ | 5.63 GB | [ModelScope](https://modelscope.cn/models/Comfy-Org/z_image_turbo/resolve/master/split_files/text_encoders/qwen_3_4b_fp8_mixed.safetensors) |
| ae.safetensors | vae/ | 0.34 GB | [ModelScope](https://modelscope.cn/models/Comfy-Org/z_image_turbo/resolve/master/split_files/vae/ae.safetensors) |
| RealESRGAN_x4.pth | upscale_models/ | 0.07 GB | [ModelScope](https://modelscope.cn/models/AI-ModelScope/Real-ESRGAN/resolve/master/RealESRGAN_x4.pth) |

## 文生视频（Wan2.2 TI2V-5B）

| 文件 | 放置目录 | 大小 | 下载 |
|---|---|---|---|
| wan2.2_ti2v_5B_fp16.safetensors | diffusion_models/ | 10.00 GB | [ModelScope](https://modelscope.cn/models/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/master/split_files/diffusion_models/wan2.2_ti2v_5B_fp16.safetensors) |
| umt5_xxl_fp8_e4m3fn_scaled.safetensors | text_encoders/ | 6.74 GB | [ModelScope](https://modelscope.cn/models/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/master/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors) |
| wan2.2_vae.safetensors | vae/ | 1.31 GB | [ModelScope](https://modelscope.cn/models/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/master/split_files/vae/wan2.2_vae.safetensors) |
| Wan22_TI2V_5B_Turbo_lora_rank_64_fp16.safetensors | loras/ | 0.33 GB | [ModelScope](https://modelscope.cn/models/Kijai/WanVideo_comfy/resolve/master/LoRAs/Wan22-Turbo/Wan22_TI2V_5B_Turbo_lora_rank_64_fp16.safetensors) |

## 说明

- **int8_convrot** 是官方发布的 int8 量化权重（约 6.2GB），画质接近 bf16、速度更快，
  显存 12GB 可放。ComfyUI 0.27.0 起原生支持，直接选它即可，不需要额外节点。
- **备选 int8 权重**：`z_image_turbo_nvfp4.safetensors`（4.3GB）更省显存，但画质会漂移，
  适合草稿；换模型只需改 `UNETLoader` 的模型名。
- **Turbo LoRA** 只有极速版（`05`）用得到，不想要可以跳过。
- 文件名必须与工作流里的一致；改名的话在对应 `UNETLoader/CLIPLoader/VAELoader/`
  `UpscaleModelLoader/LoraLoaderModelOnly` 节点里重新选一次即可。
