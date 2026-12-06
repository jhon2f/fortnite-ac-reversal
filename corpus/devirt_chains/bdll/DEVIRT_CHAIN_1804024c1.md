# Devirtualized pseudocode — chain bdll_1804024c1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804024c1` |
| seed | `0x5fde9ff26411d0f4` |
| insns_emulated | `2078` |
| expected_insns | `8448` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803b2c46)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803b2c46` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1812 |
| raw mem_writes | 1985 |
| stmts after lifting | 3797 |
| constant-only writes before fold | 2188 |
| constant-only writes after fold  | 2188 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1362 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1803b2c36
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0xef34cbbb8ae20088
   rsp = 0x7fff001fee38
   rip = 0x1803b2c46
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2876)
    t2 = zext<?>(v2897)
    t3 = zext<?>(v2900)
    t4 = zext<?>(v2908)
    t5 = (v2807 >> 0x1d)
    t6 = zext<?>(v2936)
    t7 = zext<?>(v2939)
    t8 = concat(0x0, (((~(v2996) & ~(v3000)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3004)
   t10 = zext<?>(v3007)
   t11 = (v3008 << 0x1d)
   t12 = (v2909 | v3018)
   t13 = zext<?>(v3032)
   t14 = (v3040 >> 0x3a)
   t15 = concat(extract<63:8>(v2940), (((~(v3079) & ~(v3083)) == 1) ? 0x1 : 0x0))
   t16 = concat(extract<63:8>(v3033), ((v3092 == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, ((((~(v2996) & ~(v3000)) == 1) ? 0x1 : 0x0) & ((v3092 == 1) ? 0x1 : 0x0)))
   t18 = concat(0x0, (((((~(v2996) & ~(v3000)) == 1) ? 0x1 : 0x0) & ((v3092 == 1) ? 0x1 : 0x0)) | (((~(v3079) & ~(v3083)) == 1) ? 0x1 : 0x0)))
   t19 = concat(0x0, ((((((~(v2996) & ~(v3000)) == 1) ? 0x1 : 0x0) & ((v3092 == 1) ? 0x1 : 0x0)) | (((~(v3079) & ~(v3083)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3069)))
   t20 = zext<?>(v3119)
   t21 = (v3120 << 0x3a)
   t22 = (v3025 & v3129)
   t23 = (v3131 - v3180)
   t24 = (v3182 + v3122)
   t25 = zext<?>(v3557)
   t26 = zext<?>(v3562)
   t27 = zext<?>(v3570)
   t28 = zext<?>(v3573)
   t29 = (v3581 >> 0x1d)
   t30 = zext<?>(v3590)
   t31 = zext<?>(v3593)
   t32 = concat(0x0, ((v3612 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3620)
   t34 = (v3623 << 0x1d)
   t35 = (v3574 | v3625)
   t36 = (v3639 >> 0x3a)
   t37 = concat(0x1fffff, ((v3653 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, (((v3612 == 1) ? 0x1 : 0x0) & ((v3653 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, ((((v3612 == 1) ? 0x1 : 0x0) & ((v3653 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3641)))
   t40 = zext<?>(v3673)
   t41 = (v3674 << 0x3a)
   t42 = (v3632 & v3129)
   t43 = (v3683 - v3690)
   t44 = (v3692 + v3676)
   t45 = zext<?>(v3724)
   t46 = zext<?>(v3727)
   t47 = concat(0x0, ((v3744 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3752)
   t49 = (v3755 << 0x1d)
   t50 = (v3728 | v3757)
   t51 = concat(extract<63:8>(v3757), ((v3776 == 1) ? 0x1 : 0x0))
   t52 = concat(0x0, (((v3744 == 1) ? 0x1 : 0x0) & ((v3776 == 1) ? 0x1 : 0x0)))
   t53 = concat(0x0, ((((v3744 == 1) ? 0x1 : 0x0) & ((v3776 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3641)))
   t54 = zext<?>(v3796)
   t55 = (v3797 << 0x3a)
   t56 = (v3764 & v3129)
   t57 = (v3806 - v3813)
   t58 = (v3815 + v3799)
   t59 = zext<?>(v3831)
   t60 = zext<?>(v3880)
   t61 = zext<?>(v3896)
   t62 = (v3897 << 0x1d)
   t63 = (v3881 | v3907)
   t64 = zext<?>(v3921)
   t65 = concat(extract<63:8>(v3641), (extract<7:0>(v3641) + zext<?>(v3931)))
   t66 = zext<?>(v3946)
   t67 = (v3947 << 0x3a)
   t68 = (v3914 & v3129)
   t69 = (v3956 - v3813)
   t70 = (v3963 + v3949)
   t71 = (v4158 * v4100)
   t72 = zext<?>(v4181)
   t73 = (v4256 & v4254)
   t74 = zext<?>(v4267)
   t75 = zext<?>(v4275)
   t76 = (v4283 >> 0x1d)
   t77 = concat(0x0, (((~(v4301) & ~(v4305)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4309)
   t79 = zext<?>(v4320)
   t80 = (v4343 << 0x1d)
   t81 = (v4276 | v4353)
   t82 = (v4367 & v4369)
   t83 = (v4378 * v4265)
   t84 = (v4410 >> 0x15)
   t85 = (v4425 & v4369)
   t86 = (v4439 * v4432)
   t87 = (v4441 << 0x15)
   t88 = (v4456 + v4397)
   t89 = (v4471 >> 0x15)
   t90 = (v4473 & v4369)
   t91 = (v4487 * v4380)
   t92 = (v4489 << 0x15)
   t93 = (v4504 + v4463)
   t94 = (v4463 & v4519)
   t95 = (v4519 & v4511)
   t96 = zext<?>(v4557)
   t97 = zext<?>(v4560)
   t98 = zext<?>(v4593)
   t99 = zext<?>(v4601)
  t100 = concat(0x0, (((~(v4783) & ~(v4787)) == 1) ? 0x1 : 0x0))
  t101 = concat(0x0, (((~(v4811) & ~(v4815)) == 1) ? 0x1 : 0x0))
  t102 = (v4826 >> 0x2a)
  t103 = (v4835 & v4837)
  t104 = (v4839 * v4371)
  t105 = (v4480 * v4828)
  t106 = zext<?>(v4856)
  t107 = (v4857 * v4360)
  t108 = (v4870 >> 0x1d)
  t109 = (v4850 * v4432)
  t110 = (v4894 >> 0x15)
  t111 = zext<?>(v4923)
  t112 = (v4931 >> 0x3a)
  t113 = concat(extract<63:8>(v4371), ((v4947 == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, ((((~(v4301) & ~(v4305)) == 1) ? 0x1 : 0x0) & ((v4947 == 1) ? 0x1 : 0x0)))
  t115 = concat(0x0, (((((~(v4301) & ~(v4305)) == 1) ? 0x1 : 0x0) & ((v4947 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4933)))
  t116 = zext<?>(v4983)
  t117 = zext<?>(v4986)
  t118 = zext<?>(v4994)
  t119 = zext<?>(v5002)
  t120 = (v5010 & v5003)
  t121 = (v5012 * v4265)
  t122 = (v4432 * v5003)
  t123 = zext<?>(v5027)
  t124 = (v5028 * v4085)
  t125 = (v4864 + v4852)
  t126 = (v5039 + v5023)
  t127 = (v5047 + v5035)
  t128 = (v4890 + v4846)
  t129 = (v5063 + v4896)
  t130 = (v5055 << 0x15)
  t131 = ((v5071 + (v4489 >> 0x15)) + zext<?>(v5090))
  t132 = ((v5096 + v5019) + zext<?>(v5106))
  t133 = (v5112 + v5079)
  t134 = zext<?>(v5139)
  t135 = zext<?>(v5142)
  t136 = zext<?>(v5152)
  t137 = zext<?>(v5164)
  t138 = zext<?>(v5174)
  t139 = zext<?>(v5196)
  t140 = zext<?>(v5205)
  t141 = zext<?>(v5216)
  t142 = zext<?>(v5221)
  t143 = zext<?>(v5236)
  t144 = zext<?>(v5246)
  t145 = zext<?>(v5256)
  t146 = zext<?>(v5264)
  t147 = zext<?>(v5285)
  t148 = zext<?>(v5306)
  t149 = zext<?>(v5314)
  t150 = zext<?>(v5394)
  t151 = zext<?>(v5404)
  t152 = zext<?>(v5431)
  t153 = zext<?>(v5455)
  t154 = zext<?>(v5465)
  t155 = zext<?>(v5484)
  t156 = concat(0x0, (((~(v5508) & ~(v5512)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5524)
  t158 = zext<?>(v5534)
  t159 = zext<?>(v5545)
  t160 = zext<?>(v5553)
  t161 = zext<?>(v5561)
  t162 = concat(0x0, (((~(v5578) & ~(v5582)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v5594)
  t164 = zext<?>(v5605)
  t165 = zext<?>(v5624)
  t166 = zext<?>(v5627)
  t167 = concat(extract<63:8>(v5635), extract<7:0>(v5627))
  t168 = zext<?>(v5644)
  t169 = zext<?>(v5653)
  t170 = concat(extract<63:8>(v5286), (((~(v5663) & ~(v5667)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v5673)
  t172 = concat(extract<63:8>(v5674), ((v5687 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, ((((~(v4783) & ~(v4787)) == 1) ? 0x1 : 0x0) & ((v5687 == 1) ? 0x1 : 0x0)))
  t174 = concat(0x0, (((((~(v4783) & ~(v4787)) == 1) ? 0x1 : 0x0) & ((v5687 == 1) ? 0x1 : 0x0)) | (((~(v5663) & ~(v5667)) == 1) ? 0x1 : 0x0)))
  t175 = concat(0x0, (((~(v5709) & ~(v5713)) == 1) ? 0x1 : 0x0))
  t176 = concat(extract<63:8>(v5654), ((v5722 == 1) ? 0x1 : 0x0))
  t177 = concat(extract<63:8>(v5628), extract<7:0>(v5627))
  t178 = concat(extract<63:8>(v5628), (extract<7:0>(v5627) + (((((~(v4783) & ~(v4787)) == 1) ? 0x1 : 0x0) & ((v5687 == 1) ? 0x1 : 0x0)) | (((~(v5663) & ~(v5667)) == 1) ? 0x1 : 0x0))))
  t179 = zext<?>(v5742)
  t180 = concat(extract<63:8>(v5743), ((((~(v4811) & ~(v4815)) == 1) ? 0x1 : 0x0) & ((v5722 == 1) ? 0x1 : 0x0)))
  t181 = concat(extract<63:8>(v5743), (((((~(v4811) & ~(v4815)) == 1) ? 0x1 : 0x0) & ((v5722 == 1) ? 0x1 : 0x0)) | (((~(v5709) & ~(v5713)) == 1) ? 0x1 : 0x0)))
  t182 = concat(extract<63:8>(v5743), ((((((~(v4811) & ~(v4815)) == 1) ? 0x1 : 0x0) & ((v5722 == 1) ? 0x1 : 0x0)) | (((~(v5709) & ~(v5713)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5627)))
  t183 = concat(extract<63:8>(v5628), ((extract<7:0>(v5627) + (((((~(v4783) & ~(v4787)) == 1) ? 0x1 : 0x0) & ((v5687 == 1) ? 0x1 : 0x0)) | (((~(v5663) & ~(v5667)) == 1) ? 0x1 : 0x0))) - ((((((~(v4811) & ~(v4815)) == 1) ? 0x1 : 0x0) & ((v5722 == 1) ? 0x1 : 0x0)) | (((~(v5709) & ~(v5713)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5627))))
  t184 = concat(extract<63:8>(v5628), (((extract<7:0>(v5627) + (((((~(v4783) & ~(v4787)) == 1) ? 0x1 : 0x0) & ((v5687 == 1) ? 0x1 : 0x0)) | (((~(v5663) & ~(v5667)) == 1) ? 0x1 : 0x0))) - ((((((~(v4811) & ~(v4815)) == 1) ? 0x1 : 0x0) & ((v5722 == 1) ? 0x1 : 0x0)) | (((~(v5709) & ~(v5713)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5627))) << 0x2))
  t185 = concat(extract<63:8>(v5606), (extract<7:0>(v5605) | (((extract<7:0>(v5627) + (((((~(v4783) & ~(v4787)) == 1) ? 0x1 : 0x0) & ((v5687 == 1) ? 0x1 : 0x0)) | (((~(v5663) & ~(v5667)) == 1) ? 0x1 : 0x0))) - ((((((~(v4811) & ~(v4815)) == 1) ? 0x1 : 0x0) & ((v5722 == 1) ? 0x1 : 0x0)) | (((~(v5709) & ~(v5713)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5627))) << 0x2)))
  t186 = zext<?>(v5790)
  t187 = zext<?>(v5802)
  t188 = zext<?>(v5810)
  t189 = zext<?>(v5834)
  t190 = zext<?>(v5842)
  t191 = zext<?>(v5850)
  t192 = (v5851 << 0x1d)
  t193 = (v5485 | v5861)
  t194 = zext<?>(v5886)
  t195 = concat(extract<63:8>(v5887), extract<7:0>(v5886))
  t196 = zext<?>(v5906)
  t197 = zext<?>(v5914)
  t198 = zext<?>(v5924)
  t199 = zext<?>(v5935)
  t200 = concat(extract<63:8>(v5743), ((v5950 == 1) ? 0x1 : 0x0))
  t201 = concat(0x0, ((((~(v5508) & ~(v5512)) == 1) ? 0x1 : 0x0) & ((v5950 == 1) ? 0x1 : 0x0)))
  t202 = concat(extract<63:8>(v5743), (((~(v5963) & ~(v5967)) == 1) ? 0x1 : 0x0))
  t203 = concat(extract<63:8>(v5743), ((((~(v5963) & ~(v5967)) == 1) ? 0x1 : 0x0) | ((((~(v5508) & ~(v5512)) == 1) ? 0x1 : 0x0) & ((v5950 == 1) ? 0x1 : 0x0))))
  t204 = zext<?>(v5986)
  t205 = concat(extract<63:8>(v5743), ((((((~(v5963) & ~(v5967)) == 1) ? 0x1 : 0x0) | ((((~(v5508) & ~(v5512)) == 1) ? 0x1 : 0x0) & ((v5950 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5886)) + zext<?>(v5980)))
  t206 = zext<?>(v6005)
  t207 = (v6006 << 0x3a)
  t208 = (v5868 & v6015)
  t209 = (v6017 - v6024)
  t210 = (v6026 + v6008)
  t211 = (v6182 - v6225)
  t212 = (v6225 - v6235)
  t213 = (v6904 + v6237)
  t214 = zext<?>(v7091)
  t215 = zext<?>(v7096)
  t216 = (v7104 >> 0x17)
  t217 = concat(0x0, ((v7124 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7132)
  t219 = (v7141 << 0x17)
  t220 = (v7097 | v7143)
  t221 = (v7157 >> 0x2e)
  t222 = concat(0x0, ((v7178 == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v7182)
  t224 = zext<?>(v7190)
  t225 = (v7191 << 0x2e)
  t226 = (v7150 & v7206)
  t227 = (v7208 | v7199)
  t228 = (v5925 << 0x1d)
  t229 = (v7229 | v7222)
  t230 = zext<?>(v7238)
  t231 = (v7239 << 0x3a)
  t232 = (v7231 & v7020)
  t233 = (v7248 | v7241)
  t234 = (v7273 - v7215)
  t235 = (v7902 - v7255)
  t236 = (v7941 + v7275)
  t237 = (v9712 * v9689)
  t238 = zext<?>(v9742)
  t239 = (v9764 >> 0x1c)
  t240 = zext<?>(v9799)
  t241 = zext<?>(v9807)
  t242 = (v9833 >> 0x1d)
  t243 = zext<?>(v9842)
  t244 = concat(0x0, (((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v9885)
  t246 = (v9904 << 0x1d)
  t247 = (v9808 | v9914)
  t248 = (v9719 >> 0x39)
  t249 = zext<?>(v9955)
  t250 = zext<?>(v9963)
  t251 = (v9937 >> 0x3a)
  t252 = concat(0x0, (((~(v9989) & ~(v9993)) == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v9997)
  t254 = concat(extract<63:8>(v9998), ((v10011 == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, ((((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0) & ((v10011 == 1) ? 0x1 : 0x0)))
  t256 = concat(0x0, (((((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0) & ((v10011 == 1) ? 0x1 : 0x0)) | (((~(v9989) & ~(v9993)) == 1) ? 0x1 : 0x0)))
  t257 = concat(extract<63:8>(v10086), (extract<7:0>(v10086) + (((((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0) & ((v10011 == 1) ? 0x1 : 0x0)) | (((~(v9989) & ~(v9993)) == 1) ? 0x1 : 0x0))))
  t258 = (v9921 & v10116)
  t259 = (v10118 - v4020)
  t260 = zext<?>(v10134)
  t261 = (v10135 << 0x3a)
  t262 = (v10125 + v10137)
  t263 = (v10776 - v10747)
  t264 = (v10786 + v10747)
  t265 = -(v10790)
  t266 = (v10913 - v10790)
  t267 = (v11004 + v10996)
  t268 = -(v11041)
  t269 = -(v11076)
  t270 = (v11182 << 0x2a)
  t271 = (v11184 + v4539)
  t272 = (v11199 * v11191)
  t273 = (v11201 - v11205)
  t274 = (v11205 * v11221)
  t275 = (v11227 * v11191)
  t276 = (v11229 - v11219)
  t277 = (v11261 * v11191)
  t278 = (v11263 - v11219)
  t279 = (v11191 - v11219)
  t280 = (v11414 * v11388)
  t281 = (v11388 * v11400)
  t282 = (v11714 << 0x1c)
  t283 = (v11732 & v11725)
  t284 = (v11741 << 0x38)
  t285 = (v11734 | v11743)
  t286 = (v11764 * v11750)
  t287 = (v11796 * v11750)
  t288 = (v11766 + v11976)
  t289 = (v11798 + v12007)
  t290 = zext<?>(v12249)
  t291 = zext<?>(v12258)
  t292 = zext<?>(v12265)
  t293 = zext<?>(v12272)
  t294 = zext<?>(v12282)
  t295 = zext<?>(v12289)
  t296 = zext<?>(v12297)
  t297 = zext<?>(v12308)
  t298 = (v12319 << 0x1c)
  t299 = zext<?>(v12390)
  t300 = zext<?>(v12398)
  t301 = zext<?>(v12413)
  t302 = zext<?>(v12428)
  t303 = zext<?>(v12451)
  t304 = zext<?>(v12459)
  t305 = concat(0x0, (((~(v12493) & ~(v12497)) == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v12503)
  t307 = zext<?>(v12574)
  t308 = zext<?>(v12583)
  t309 = zext<?>(v12600)
  t310 = zext<?>(v12736)
  t311 = zext<?>(v12745)
  t312 = (v12770 & v12336)
  t313 = (v12762 << 0x38)
  t314 = (v12772 + v12779)
  t315 = (v12786 + v12007)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2056)
  t331 = extract<55:48>(v2056)
  t332 = extract<47:40>(v2056)
  t333 = extract<39:32>(v2056)
  t334 = extract<31:24>(v2056)
  t335 = extract<23:16>(v2056)
  t336 = extract<15:8>(v2056)
  t337 = extract<63:56>(v2048)
  t338 = extract<55:48>(v2048)
  t339 = extract<47:40>(v2048)
  t340 = extract<39:32>(v2048)
  t341 = extract<31:24>(v2048)
  t342 = extract<23:16>(v2048)
  t343 = extract<15:8>(v2048)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = extract<63:56>(v2055)
  t352 = extract<55:48>(v2055)
  t353 = extract<47:40>(v2055)
  t354 = extract<39:32>(v2055)
  t355 = extract<31:24>(v2055)
  t356 = extract<23:16>(v2055)
  t357 = extract<15:8>(v2055)
  t358 = extract<63:56>(v2054)
  t359 = extract<55:48>(v2054)
  t360 = extract<47:40>(v2054)
  t361 = extract<39:32>(v2054)
  t362 = extract<31:24>(v2054)
  t363 = extract<23:16>(v2054)
  t364 = extract<15:8>(v2054)
  t365 = extract<63:56>(v2051)
  t366 = extract<55:48>(v2051)
  t367 = extract<47:40>(v2051)
  t368 = extract<39:32>(v2051)
  t369 = extract<31:24>(v2051)
  t370 = extract<23:16>(v2051)
  t371 = extract<15:8>(v2051)
  t372 = extract<63:56>(v2247)
  t373 = extract<55:48>(v2247)
  t374 = extract<47:40>(v2247)
  t375 = extract<39:32>(v2247)
  t376 = extract<31:24>(v2247)
  t377 = extract<23:16>(v2247)
  t378 = extract<15:8>(v2247)
  t379 = extract<63:56>(v2058)
  t380 = extract<55:48>(v2058)
  t381 = extract<47:40>(v2058)
  t382 = extract<39:32>(v2058)
  t383 = extract<31:24>(v2058)
  t384 = extract<23:16>(v2058)
  t385 = extract<15:8>(v2058)
  t386 = extract<63:56>(v2053)
  t387 = extract<55:48>(v2053)
  t388 = extract<47:40>(v2053)
  t389 = extract<39:32>(v2053)
  t390 = extract<31:24>(v2053)
  t391 = extract<23:16>(v2053)
  t392 = extract<15:8>(v2053)
  t393 = extract<63:56>(v2057)
  t394 = extract<55:48>(v2057)
  t395 = extract<47:40>(v2057)
  t396 = extract<39:32>(v2057)
  t397 = extract<31:24>(v2057)
  t398 = extract<23:16>(v2057)
  t399 = extract<15:8>(v2057)
  t400 = extract<31:0>(v2807)
  t401 = extract<31:0>(v2895)
  t402 = (v2897 & 0x1fffffff)
  t403 = (v2876 & 0x1fffffff)
  t404 = extract<63:56>(v2807)
  t405 = extract<55:48>(v2807)
  t406 = extract<47:40>(v2807)
  t407 = extract<39:32>(v2807)
  t408 = extract<31:24>(v2807)
  t409 = extract<23:16>(v2807)
  t410 = extract<15:8>(v2807)
  t411 = extract<31:0>(v2929)
  t412 = (v2936 & 0x1fffffff)
  t413 = (v2900 - v2908)
  t414 = extract<31:0>(v3002)
  t415 = (extract<31:0>(v2929) + v3004)
  t416 = (v3007 & 0x1fffffff)
  t417 = (v2939 - v3032)
  t418 = (v3004 & 0x1fffffff)
  t419 = ((((((~(v2996) & ~(v3000)) == 1) ? 0x1 : 0x0) & ((v3092 == 1) ? 0x1 : 0x0)) | (((~(v3079) & ~(v3083)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3069))
  t420 = zext<?>(v3118)
  t421 = extract<31:0>(v3555)
  t422 = (v3557 & 0x1fffffff)
  t423 = extract<31:0>((0x48 + v3555))
  t424 = (v3570 & 0x1fffffff)
  t425 = extract<31:0>(v3583)
  t426 = (v3590 & 0x1fffffff)
  t427 = (v3573 - 0x48)
  t428 = extract<31:0>((v3618 + v3583))
  t429 = (v3620 & 0x1fffffff)
  t430 = ((((v3612 == 1) ? 0x1 : 0x0) & ((v3653 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3641))
  t431 = zext<?>(v3672)
  t432 = extract<31:0>((0x20 + v3555))
  t433 = (v3724 & 0x1fffffff)
  t434 = (v3727 - 0x20)
  t435 = extract<31:0>((v3750 + v3583))
  t436 = (v3752 & 0x1fffffff)
  t437 = ((((v3744 == 1) ? 0x1 : 0x0) & ((v3776 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3641))
  t438 = zext<?>(v3795)
  t439 = extract<31:0>((0x30 + v3555))
  t440 = (v3831 & 0x1fffffff)
  t441 = (v3880 - v3562)
  t442 = (extract<31:0>(v3583) + zext<?>(v3890))
  t443 = (v3896 & 0x1fffffff)
  t444 = (v3921 - v3593)
  t445 = (extract<7:0>(v3641) + zext<?>(v3931))
  t446 = zext<?>(v3945)
  t447 = extract<63:56>(v3994)
  t448 = extract<55:48>(v3994)
  t449 = extract<47:40>(v3994)
  t450 = extract<39:32>(v3994)
  t451 = extract<31:24>(v3994)
  t452 = extract<23:16>(v3994)
  t453 = extract<15:8>(v3994)
  t454 = extract<63:56>(v4020)
  t455 = extract<55:48>(v4020)
  t456 = extract<47:40>(v4020)
  t457 = extract<39:32>(v4020)
  t458 = extract<31:24>(v4020)
  t459 = extract<23:16>(v4020)
  t460 = extract<15:8>(v4020)
  t461 = extract<63:56>(v4033)
  t462 = extract<55:48>(v4033)
  t463 = extract<47:40>(v4033)
  t464 = extract<39:32>(v4033)
  t465 = extract<31:24>(v4033)
  t466 = extract<23:16>(v4033)
  t467 = extract<15:8>(v4033)
  t468 = extract<63:56>(v4046)
  t469 = extract<55:48>(v4046)
  t470 = extract<47:40>(v4046)
  t471 = extract<39:32>(v4046)
  t472 = extract<31:24>(v4046)
  t473 = extract<23:16>(v4046)
  t474 = extract<15:8>(v4046)
  t475 = extract<63:56>(v4059)
  t476 = extract<55:48>(v4059)
  t477 = extract<47:40>(v4059)
  t478 = extract<39:32>(v4059)
  t479 = extract<31:24>(v4059)
  t480 = extract<23:16>(v4059)
  t481 = extract<15:8>(v4059)
  t482 = extract<63:56>(v4100)
  t483 = extract<55:48>(v4100)
  t484 = extract<47:40>(v4100)
  t485 = extract<39:32>(v4100)
  t486 = extract<31:24>(v4100)
  t487 = extract<23:16>(v4100)
  t488 = extract<15:8>(v4100)
  t489 = extract<63:56>(v4113)
  t490 = extract<55:48>(v4113)
  t491 = extract<47:40>(v4113)
  t492 = extract<39:32>(v4113)
  t493 = extract<31:24>(v4113)
  t494 = extract<23:16>(v4113)
  t495 = extract<15:8>(v4113)
  t496 = extract<31:0>(v4160)
  t497 = extract<63:56>(v4160)
  t498 = extract<55:48>(v4160)
  t499 = extract<47:40>(v4160)
  t500 = extract<39:32>(v4160)
  t501 = extract<31:24>(v4160)
  t502 = extract<23:16>(v4160)
  t503 = extract<15:8>(v4160)
  t504 = (v4181 & 0x1fffffff)
  t505 = -(v4267)
  t506 = (extract<31:0>(v4285) + extract<31:0>(v4307))
  t507 = (v4309 & 0x1fffffff)
  t508 = extract<31:24>(v4320)
  t509 = extract<23:16>(v4320)
  t510 = extract<15:8>(v4320)
  t511 = extract<7:0>(v4320)
  t512 = extract<63:56>(v4265)
  t513 = extract<55:48>(v4265)
  t514 = extract<47:40>(v4265)
  t515 = extract<39:32>(v4265)
  t516 = extract<31:24>(v4265)
  t517 = extract<23:16>(v4265)
  t518 = extract<15:8>(v4265)
  t519 = extract<63:56>(v4393)
  t520 = extract<55:48>(v4393)
  t521 = extract<47:40>(v4393)
  t522 = extract<39:32>(v4393)
  t523 = extract<31:24>(v4393)
  t524 = extract<23:16>(v4393)
  t525 = extract<15:8>(v4393)
  t526 = extract<63:56>(v4085)
  t527 = extract<55:48>(v4085)
  t528 = extract<47:40>(v4085)
  t529 = extract<39:32>(v4085)
  t530 = extract<31:24>(v4085)
  t531 = extract<23:16>(v4085)
  t532 = extract<15:8>(v4085)
  t533 = extract<63:56>(v4441)
  t534 = extract<55:48>(v4441)
  t535 = extract<47:40>(v4441)
  t536 = extract<39:32>(v4441)
  t537 = extract<31:24>(v4441)
  t538 = extract<23:16>(v4441)
  t539 = extract<15:8>(v4441)
  t540 = extract<63:56>(v4489)
  t541 = extract<55:48>(v4489)
  t542 = extract<47:40>(v4489)
  t543 = extract<39:32>(v4489)
  t544 = extract<31:24>(v4489)
  t545 = extract<23:16>(v4489)
  t546 = extract<15:8>(v4489)
  t547 = extract<63:56>(v4521)
  t548 = extract<55:48>(v4521)
  t549 = extract<47:40>(v4521)
  t550 = extract<39:32>(v4521)
  t551 = extract<31:24>(v4521)
  t552 = extract<23:16>(v4521)
  t553 = extract<15:8>(v4521)
  t554 = extract<63:56>(v4539)
  t555 = extract<55:48>(v4539)
  t556 = extract<47:40>(v4539)
  t557 = extract<39:32>(v4539)
  t558 = extract<31:24>(v4539)
  t559 = extract<23:16>(v4539)
  t560 = extract<15:8>(v4539)
  t561 = extract<31:0>(v4511)
  t562 = (v4557 & 0x1fffffff)
  t563 = -(v4601)
  t564 = (((~(v4811) & ~(v4815)) == 1) ? 0x1 : 0x0)
  t565 = extract<31:0>(v4817)
  t566 = (extract<31:0>(v4828) >> 0x15)
  t567 = extract<63:56>(v4872)
  t568 = extract<55:48>(v4872)
  t569 = extract<47:40>(v4872)
  t570 = extract<39:32>(v4872)
  t571 = extract<31:24>(v4872)
  t572 = extract<23:16>(v4872)
  t573 = extract<15:8>(v4872)
  t574 = extract<63:56>((v4489 >> 0x15))
  t575 = extract<55:48>((v4489 >> 0x15))
  t576 = extract<47:40>((v4489 >> 0x15))
  t577 = extract<39:32>((v4489 >> 0x15))
  t578 = extract<31:24>((v4489 >> 0x15))
  t579 = extract<23:16>((v4489 >> 0x15))
  t580 = extract<15:8>((v4489 >> 0x15))
  t581 = (v4489 >> 0x15)
  t582 = (v4593 >> 0xd)
  t583 = (((((~(v4301) & ~(v4305)) == 1) ? 0x1 : 0x0) & ((v4947 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4933))
  t584 = zext<?>(v4982)
  t585 = (v4983 << 0x10)
  t586 = (v4986 | v4923)
  t587 = (v4994 & 0x3fffff)
  t588 = (v5002 >> 0x15)
  t589 = (v5086 - v4393)
  t590 = (v4868 - v5086)
  t591 = extract<63:56>(v5120)
  t592 = extract<55:48>(v5120)
  t593 = extract<47:40>(v5120)
  t594 = extract<39:32>(v5120)
  t595 = extract<31:24>(v5120)
  t596 = extract<23:16>(v5120)
  t597 = extract<15:8>(v5120)
  t598 = extract<31:0>(v5120)
  t599 = (v5139 << 0xd)
  t600 = (extract<31:0>(v5150) | v5142)
  t601 = extract<31:0>(v5162)
  t602 = (v5152 + extract<31:0>(v4817))
  t603 = extract<63:56>(v5175)
  t604 = extract<55:48>(v5175)
  t605 = extract<47:40>(v5175)
  t606 = extract<39:32>(v5175)
  t607 = extract<31:24>(v5174)
  t608 = extract<23:16>(v5174)
  t609 = extract<15:8>(v5174)
  t610 = (v5164 - v5174)
  t611 = (v5196 + v5152)
  t612 = extract<31:0>((v5206 * 0x2))
  t613 = (v5216 & 0x3fff)
  t614 = extract<31:24>(v5221)
  t615 = extract<23:16>(v5221)
  t616 = extract<15:8>(v5221)
  t617 = (v5221 << 0x4)
  t618 = (v5205 >> 0xd)
  t619 = (v5246 << 0x12)
  t620 = (v5256 | v5236)
  t621 = (v5264 & 0xffffff0)
  t622 = (v5205 & 0x1fffffff)
  t623 = (v5246 & 0x3fff)
  t624 = extract<31:24>(v5314)
  t625 = extract<23:16>(v5314)
  t626 = extract<15:8>(v5314)
  t627 = extract<7:0>(v5314)
  t628 = extract<63:56>(v5371)
  t629 = extract<55:48>(v5371)
  t630 = extract<47:40>(v5371)
  t631 = extract<39:32>(v5371)
  t632 = extract<31:24>(v5264)
  t633 = extract<23:16>(v5264)
  t634 = extract<15:8>(v5264)
  t635 = (v5264 & 0xfffffff)
  t636 = (v5264 << 0x1c)
  t637 = (v5404 + 0x8)
  t638 = (v5404 & 0x1ffffff0)
  t639 = (v5404 & 0x1fffffff)
  t640 = extract<63:56>(v5466)
  t641 = extract<55:48>(v5466)
  t642 = extract<47:40>(v5466)
  t643 = extract<39:32>(v5466)
  t644 = extract<31:24>(v5465)
  t645 = extract<23:16>(v5465)
  t646 = extract<15:8>(v5465)
  t647 = (v5431 & 0x1fffffff)
  t648 = (v5455 - v5465)
  t649 = (v5484 - v5465)
  t650 = extract<31:0>(v5514)
  t651 = (extract<31:0>(v5514) + zext<?>(v5518))
  t652 = (v5394 >> 0x1)
  t653 = (v5205 >> 0x17)
  t654 = (v5553 & 0xf)
  t655 = (v5285 - v5394)
  t656 = (v5285 - v5236)
  t657 = ((extract<31:0>(v5584) + v5561) + zext<?>(v5588))
  t658 = (v5306 >> 0x1b)
  t659 = extract<31:0>(v5622)
  t660 = (v5624 >> 0x10)
  t661 = (v5164 + v5152)
  t662 = (v5644 & 0x1fffffff)
  t663 = -(v5653)
  t664 = (v5152 + extract<31:0>(v5671))
  t665 = (v5673 & 0x1fffffff)
  t666 = (v5306 - v5653)
  t667 = (v5174 & 0x1fffffff)
  t668 = (extract<7:0>(v5605) | (((extract<7:0>(v5627) + (((((~(v4783) & ~(v4787)) == 1) ? 0x1 : 0x0) & ((v5687 == 1) ? 0x1 : 0x0)) | (((~(v5663) & ~(v5667)) == 1) ? 0x1 : 0x0))) - ((((((~(v4811) & ~(v4815)) == 1) ? 0x1 : 0x0) & ((v5722 == 1) ? 0x1 : 0x0)) | (((~(v5709) & ~(v5713)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5627))) << 0x2))
  t669 = zext<?>(v5789)
  t670 = extract<31:24>(v5790)
  t671 = extract<23:16>(v5790)
  t672 = extract<15:8>(v5790)
  t673 = (v5790 << 0x4)
  t674 = (v5802 + v5594)
  t675 = extract<63:56>(v5811)
  t676 = extract<55:48>(v5811)
  t677 = extract<47:40>(v5811)
  t678 = extract<39:32>(v5811)
  t679 = extract<31:24>(v5810)
  t680 = extract<23:16>(v5810)
  t681 = extract<15:8>(v5810)
  t682 = (v5810 << 0x1b)
  t683 = (v5834 | v5545)
  t684 = (v5534 + v5842)
  t685 = (v5810 >> 0x2)
  t686 = (v5842 & 0x1fffffff)
  t687 = (v5850 & 0x1fffffff)
  t688 = (v5842 + v5524)
  t689 = (v5924 & 0x1fffffff)
  t690 = (v5524 & 0x1fffffff)
  t691 = (v5906 - v5935)
  t692 = (v5914 - v5935)
  t693 = extract<31:0>((v5971 + v5894))
  t694 = extract<31:24>((v5971 + v5894))
  t695 = extract<23:16>((v5971 + v5894))
  t696 = extract<15:8>((v5971 + v5894))
  t697 = ((((((~(v5963) & ~(v5967)) == 1) ? 0x1 : 0x0) | ((((~(v5508) & ~(v5512)) == 1) ? 0x1 : 0x0) & ((v5950 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5886)) + zext<?>(v5980))
  t698 = zext<?>(v6004)
  t699 = extract<63:56>(v6237)
  t700 = extract<55:48>(v6237)
  t701 = extract<47:40>(v6237)
  t702 = extract<39:32>(v6237)
  t703 = extract<31:24>(v6237)
  t704 = extract<23:16>(v6237)
  t705 = extract<15:8>(v6237)
  t706 = extract<31:0>((0x38 + v7089))
  t707 = (v7091 & 0x7fffff)
  t708 = (v7096 - 0x38)
  t709 = (extract<31:0>(v7108) + extract<31:0>(v7130))
  t710 = (v7132 & 0x7fffff)
  t711 = (extract<31:0>(v7180) & extract<31:0>(v7130))
  t712 = (v7182 + extract<31:0>(v7159))
  t713 = zext<?>(v5993)
  t714 = extract<63:56>(v7255)
  t715 = extract<55:48>(v7255)
  t716 = extract<47:40>(v7255)
  t717 = extract<39:32>(v7255)
  t718 = extract<31:24>(v7255)
  t719 = extract<23:16>(v7255)
  t720 = extract<15:8>(v7255)
  t721 = extract<63:56>(v9643)
  t722 = extract<55:48>(v9643)
  t723 = extract<47:40>(v9643)
  t724 = extract<39:32>(v9643)
  t725 = extract<31:24>(v9643)
  t726 = extract<23:16>(v9643)
  t727 = extract<15:8>(v9643)
  t728 = extract<31:0>(v9719)
  t729 = (v9742 & 0x1fffffff)
  t730 = extract<31:0>(v9835)
  t731 = -(v9799)
  t732 = (v9842 + extract<31:0>(v9866))
  t733 = (v9885 & 0x1fffffff)
  t734 = -(v9955)
  t735 = (extract<31:0>(v9835) + extract<31:0>(v9866))
  t736 = (v9997 & 0x1fffffff)
  t737 = (extract<7:0>(v10086) + (((((~(v9860) & ~(v9864)) == 1) ? 0x1 : 0x0) & ((v10011 == 1) ? 0x1 : 0x0)) | (((~(v9989) & ~(v9993)) == 1) ? 0x1 : 0x0)))
  t738 = zext<?>(v10133)
  t739 = extract<63:56>(v10164)
  t740 = extract<55:48>(v10164)
  t741 = extract<47:40>(v10164)
  t742 = extract<39:32>(v10164)
  t743 = extract<31:24>(v10164)
  t744 = extract<23:16>(v10164)
  t745 = extract<15:8>(v10164)
  t746 = extract<63:56>(v11020)
  t747 = extract<55:48>(v11020)
  t748 = extract<47:40>(v11020)
  t749 = extract<39:32>(v11020)
  t750 = extract<31:24>(v11020)
  t751 = extract<23:16>(v11020)
  t752 = extract<15:8>(v11020)
  t753 = extract<63:56>(v11055)
  t754 = extract<55:48>(v11055)
  t755 = extract<47:40>(v11055)
  t756 = extract<39:32>(v11055)
  t757 = extract<31:24>(v11055)
  t758 = extract<23:16>(v11055)
  t759 = extract<15:8>(v11055)
  t760 = extract<63:56>(v11099)
  t761 = extract<55:48>(v11099)
  t762 = extract<47:40>(v11099)
  t763 = extract<39:32>(v11099)
  t764 = extract<31:24>(v11099)
  t765 = extract<23:16>(v11099)
  t766 = extract<15:8>(v11099)
  t767 = extract<63:56>(v11367)
  t768 = extract<55:48>(v11367)
  t769 = extract<47:40>(v11367)
  t770 = extract<39:32>(v11367)
  t771 = extract<31:24>(v11367)
  t772 = extract<23:16>(v11367)
  t773 = extract<15:8>(v11367)
  t774 = extract<63:56>(v11464)
  t775 = extract<55:48>(v11464)
  t776 = extract<47:40>(v11464)
  t777 = extract<39:32>(v11464)
  t778 = extract<31:24>(v11464)
  t779 = extract<23:16>(v11464)
  t780 = extract<15:8>(v11464)
  t781 = (0x541 * v5221)
  t782 = (v5221 * 0x3d0)
  t783 = (0x3d0 * v5314)
  t784 = (v12265 << 0xe)
  t785 = (v5221 * 0x344c)
  t786 = (v12282 << 0xe)
  t787 = (v12272 + v12258)
  t788 = (v12297 + v12289)
  t789 = extract<63:56>(v12336)
  t790 = extract<55:48>(v12336)
  t791 = extract<47:40>(v12336)
  t792 = extract<39:32>(v12336)
  t793 = extract<31:24>(v12336)
  t794 = extract<23:16>(v12336)
  t795 = extract<15:8>(v12336)
  t796 = (v12297 & 0xfffffff)
  t797 = (v12308 & 0xfffffff)
  t798 = (0x344c * v5314)
  t799 = (v12282 >> 0xe)
  t800 = (v12265 >> 0xe)
  t801 = (v12258 - v12390)
  t802 = (v5790 * 0x1d1303d0)
  t803 = extract<31:24>(v12503)
  t804 = extract<23:16>(v12503)
  t805 = extract<15:8>(v12503)
  t806 = extract<7:0>(v12503)
  t807 = (v12249 + v12428)
  t808 = (v12574 + v12451)
  t809 = (v12583 + v12459)
  t810 = (v12398 - v12390)
  t811 = extract<63:56>(v12632)
  t812 = extract<55:48>(v12632)
  t813 = extract<47:40>(v12632)
  t814 = extract<39:32>(v12632)
  t815 = extract<31:24>(v12632)
  t816 = extract<23:16>(v12632)
  t817 = extract<15:8>(v12632)
  t818 = extract<63:56>(v12645)
  t819 = extract<55:48>(v12645)
  t820 = extract<47:40>(v12645)
  t821 = extract<39:32>(v12645)
  t822 = extract<31:24>(v12645)
  t823 = extract<23:16>(v12645)
  t824 = extract<15:8>(v12645)
  t825 = extract<63:56>(v12658)
  t826 = extract<55:48>(v12658)
  t827 = extract<47:40>(v12658)
  t828 = extract<39:32>(v12658)
  t829 = extract<31:24>(v12658)
  t830 = extract<23:16>(v12658)
  t831 = extract<15:8>(v12658)
  t832 = extract<63:56>(v12671)
  t833 = extract<55:48>(v12671)
  t834 = extract<47:40>(v12671)
  t835 = extract<39:32>(v12671)
  t836 = extract<31:24>(v12671)
  t837 = extract<23:16>(v12671)
  t838 = extract<15:8>(v12671)
  t839 = extract<63:56>(v12684)
  t840 = extract<55:48>(v12684)
  t841 = extract<47:40>(v12684)
  t842 = extract<39:32>(v12684)
  t843 = extract<31:24>(v12684)
  t844 = extract<23:16>(v12684)
  t845 = extract<15:8>(v12684)
  t846 = extract<63:56>(v12710)
  t847 = extract<55:48>(v12710)
  t848 = extract<47:40>(v12710)
  t849 = extract<39:32>(v12710)
  t850 = extract<31:24>(v12710)
  t851 = extract<23:16>(v12710)
  t852 = extract<15:8>(v12710)
  t853 = extract<63:56>(v12723)
  t854 = extract<55:48>(v12723)
  t855 = extract<47:40>(v12723)
  t856 = extract<39:32>(v12723)
  t857 = extract<31:24>(v12723)
  t858 = extract<23:16>(v12723)
  t859 = extract<15:8>(v12723)
  t860 = ((v12600 + extract<31:0>(v12499)) + zext<?>(v12611))
  t861 = (v12736 + v12503)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808f8e83: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ec1eb1: mov rbp, rsp
    rbp = v2770;

    // 0x180ec1ebb: mov r13, r12
    r13 = v2673;

    // 0x180ec1ebe: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180ec1ecd: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180ec1ed5: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x180ec1f0a: mov r11, rdx
    r11 = v2853;

    // 0x180ec1f24: lea edx, [rax + rdi]
    rdx = t1;

    // 0x180ec1f2e: mov rcx, rdi
    rcx = v2807;

    // 0x180ec1f31: mov esi, ecx
    rsi = t2;

    // 0x180ec1f33: and esi, ebx
    rsi = t3;

    // 0x180ec1f35: and edx, ebx
    rdx = t4;

    // 0x180ec1f37: mov r10, rdi
    r10 = v2807;

    // 0x180ec1f3e: shr rdi, 0x1d
    rdi = t5;

    // 0x180ec1f42: mov ecx, edi
    rcx = t6;

    // 0x180ec1f44: and ecx, ebx
    rcx = t7;

    // 0x180ec1f46: mov r8, rax
    r8 = v2872;

    // 0x180ec1f49: mov r9, rax
    r9 = v2872;

    // 0x180ec1f69: seta al
    rax = t8;

    // 0x180ec1f6c: lea esi, [rax + r8]
    rsi = t9;

    // 0x180ec1f70: add edi, esi
    rdi = t10;

    // 0x180ec1f72: mov ebx, edi
    rbx = t10;

    // 0x180ec1f74: shl rdi, 0x1d
    rdi = t11;

    // 0x180ec1f78: or rdx, rdi
    rdx = t12;

    // 0x180ec1f7b: and ebx, r14d
    rbx = t13;

    // 0x180ec1f7e: mov rdi, r10
    rdi = v2916;

    // 0x180ec1f81: shr rdi, 0x3a
    rdi = t14;

    // 0x180ec1f85: mov r8, r9
    r8 = v2949;

    // 0x180ec1f93: add dil, r8b
    rdi = v3042;

    // 0x180ec1f98: seta cl
    rcx = t15;

    // 0x180ec1fa1: sete bl
    rbx = t16;

    // 0x180ec1fa4: and al, bl
    rax = t17;

    // 0x180ec1fa6: or al, cl
    rax = t18;

    // 0x180ec1fa8: add al, dil
    rax = t19;

    // 0x180ec1fab: movzx eax, al
    rax = t20;

    // 0x180ec1fae: shl rax, 0x3a
    rax = t21;

    // 0x180ec1fbc: and rdx, r15
    rdx = t22;

    // 0x180ec1fbf: mov r8, r9
    r8 = v2949;

    // 0x180ec1fc2: mov rsi, r9
    rsi = v2949;

    // 0x180ec1fcf: xor rsi, rdi
    rsi = v3142;

    // 0x180ec1fd6: mov rcx, rsi
    rcx = v3151;

    // 0x180ec1fdd: mov r9, rsi
    r9 = v3151;

    // 0x180ec1fee: sub rdx, r10
    rdx = t23;

    // 0x180ec1ff1: add rdx, rax
    rdx = t24;

    // 0x180ec1ffb: mov rax, r8
    rax = v3138;

    // 0x180ec2008: xor rax, rsi
    rax = v3211;

    // 0x180ec200f: mov rcx, rax
    rcx = v3220;

    // 0x180ec2016: mov rdi, rax
    rdi = v3220;

    // 0x180ec2054: mov rax, r8
    rax = v3138;

    // 0x180ec2068: xor rax, rsi
    rax = v3336;

    // 0x180ec206f: mov rcx, rax
    rcx = v3345;

    // 0x180ec2076: mov rdi, rax
    rdi = v3345;

    // 0x180ec20af: mov rax, r8
    rax = v3138;

    // 0x180ec20bc: xor rax, rsi
    rax = v3448;

    // 0x180ec20c3: mov rcx, rax
    rcx = v3457;

    // 0x180ec20ca: mov rdi, rax
    rdi = v3457;

    // 0x180ec210d: mov r8, qword ptr [r13 + 8]
    r8 = v2059;

    // 0x180ec2111: mov edi, r8d
    rdi = t25;

    // 0x180ec2119: and edi, ebx
    rdi = t26;

    // 0x180ec211b: lea eax, [r8 + 0x48]
    rax = t27;

    // 0x180ec211f: and eax, ebx
    rax = t28;

    // 0x180ec2121: mov rcx, r8
    rcx = v3555;

    // 0x180ec2124: shr rcx, 0x1d
    rcx = t29;

    // 0x180ec2128: mov esi, ecx
    rsi = t30;

    // 0x180ec212a: and esi, ebx
    rsi = t31;

    // 0x180ec2138: setb r9b
    r9 = t32;

    // 0x180ec213c: lea r11d, [r9 + rcx]
    r11 = t33;

    // 0x180ec2140: mov r10, r11
    r10 = v3621;

    // 0x180ec2143: shl r10, 0x1d
    r10 = t34;

    // 0x180ec2147: or rax, r10
    rax = t35;

    // 0x180ec214a: mov r10, r8
    r10 = v3555;

    // 0x180ec214d: shr r10, 0x3a
    r10 = t36;

    // 0x180ec2158: sete bl
    rbx = t37;

    // 0x180ec215b: and r9b, bl
    r9 = t38;

    // 0x180ec215e: add r9b, r10b
    r9 = t39;

    // 0x180ec2161: movzx r9d, r9b
    r9 = t40;

    // 0x180ec2165: shl r9, 0x3a
    r9 = t41;

    // 0x180ec2169: and rax, r15
    rax = t42;

    // 0x180ec2173: sub rax, r11
    rax = t43;

    // 0x180ec2176: add rax, r9
    rax = t44;

    // 0x180ec217d: add rax, r12
    rax = v3266;

    // 0x180ec2185: lea r12d, [r8 + 0x20]
    r12 = t45;

    // 0x180ec2189: and r12d, r13d
    r12 = t46;

    // 0x180ec2193: setb r9b
    r9 = t47;

    // 0x180ec2197: lea r11d, [r9 + rcx]
    r11 = t48;

    // 0x180ec219b: mov rbx, r11
    rbx = v3753;

    // 0x180ec219e: shl rbx, 0x1d
    rbx = t49;

    // 0x180ec21a2: or r12, rbx
    r12 = t50;

    // 0x180ec21ac: sete bl
    rbx = t51;

    // 0x180ec21af: and r9b, bl
    r9 = t52;

    // 0x180ec21b2: add r9b, r10b
    r9 = t53;

    // 0x180ec21b5: movzx r9d, r9b
    r9 = t54;

    // 0x180ec21b9: shl r9, 0x3a
    r9 = t55;

    // 0x180ec21bd: and r12, r15
    r12 = t56;

    // 0x180ec21c7: sub r12, r11
    r12 = t57;

    // 0x180ec21ca: add r12, r9
    r12 = t58;

    // 0x180ec21cd: lea r9d, [r8 + 0x30]
    r9 = t59;

    // 0x180ec21d5: mov r13, r14
    r13 = v3537;

    // 0x180ec21dc: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3266;

    // 0x180ec21e0: add r12, rbx
    r12 = v3851;

    // 0x180ec21e3: mov r8, qword ptr [rbp - 0x68]
    r8 = v2853;

    // 0x180ec21f8: and r9d, r14d
    r9 = t60;

    // 0x180ec21fe: adc ecx, 0
    rcx = t61;

    // 0x180ec2201: mov edi, ecx
    rdi = t61;

    // 0x180ec2203: shl rcx, 0x1d
    rcx = t62;

    // 0x180ec2207: or r9, rcx
    r9 = t63;

    // 0x180ec220a: and edi, r14d
    rdi = t64;

    // 0x180ec220f: adc r10b, 0
    r10 = t65;

    // 0x180ec2213: movzx ecx, r10b
    rcx = t66;

    // 0x180ec2217: shl rcx, 0x3a
    rcx = t67;

    // 0x180ec221b: and r9, r15
    r9 = t68;

    // 0x180ec221e: sub r9, r11
    r9 = t69;

    // 0x180ec2221: add r9, rcx
    r9 = t70;

    // 0x180ec2224: mov r14, qword ptr [rbp - 0x178]
    r14 = v2792;

    // 0x180ec222b: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x180ec2235: mov rcx, qword ptr [r14 + 0x38]
    rcx = v2050;

    // 0x180ec2240: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2234;

    // 0x180ec224b: mov rcx, qword ptr [r14 + 0x78]
    rcx = v2048;

    // 0x180ec2256: mov rcx, qword ptr [r14 + 0x80]
    rcx = v2049;

    // 0x180ec2264: mov rcx, qword ptr [r14 + 0xa0]
    rcx = v2055;

    // 0x180ec2272: mov rcx, qword ptr [r14 + 0xb8]
    rcx = v2054;

    // 0x180ec2280: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2398;

    // 0x180ec228e: mov r10, qword ptr [r14 + 0xf0]
    r10 = v2247;

    // 0x180ec22a3: mov rsi, qword ptr [r14 + 0x120]
    rsi = v2058;

    // 0x180ec22b1: mov rcx, qword ptr [r14 + 0x138]
    rcx = v2053;

    // 0x180ec22f4: imul r14, rsi
    r14 = t71;

    // 0x180ec22ff: lea r11d, [rcx + r14]
    r11 = t72;

    // 0x180ec2303: mov r15, r14
    r15 = v4160;

    // 0x180ec230a: mov esi, r11d
    rsi = t72;

    // 0x180ec230d: sub r11d, edx
    r11 = t72;

    // 0x180ec2318: add r9, rbx
    r9 = v3851;

    // 0x180ec2335: mov rdx, r10
    rdx = v4085;

    // 0x180ec2338: and rdx, rdi
    rdx = t73;

    // 0x180ec233b: mov r8, rdx
    r8 = v4258;

    // 0x180ec233e: and esi, eax
    rsi = t74;

    // 0x180ec2340: and r11d, eax
    r11 = t75;

    // 0x180ec2343: mov rdi, r15
    rdi = v4184;

    // 0x180ec2346: shr rdi, 0x1d
    rdi = t76;

    // 0x180ec234e: seta bl
    rbx = t77;

    // 0x180ec2351: add edi, ebx
    rdi = t78;

    // 0x180ec2353: mov ecx, edi
    rcx = t78;

    // 0x180ec2355: and ecx, eax
    rcx = t79;

    // 0x180ec235d: sbb edi, 0
    rdi = t78;

    // 0x180ec2360: mov edx, edi
    rdx = t78;

    // 0x180ec2362: shl rdi, 0x1d
    rdi = t80;

    // 0x180ec2366: or r11, rdi
    r11 = t81;

    // 0x180ec2369: mov r15, r11
    r15 = v4360;

    // 0x180ec2371: and r15, rdi
    r15 = t82;

    // 0x180ec2374: mov rcx, r15
    rcx = v4371;

    // 0x180ec2377: mov rax, r8
    rax = v4265;

    // 0x180ec2381: imul rcx, r8
    rcx = t83;

    // 0x180ec2385: mov rsi, rcx
    rsi = v4393;

    // 0x180ec238f: mov r12, r10
    r12 = v4085;

    // 0x180ec2392: mov r8, r10
    r8 = v4085;

    // 0x180ec239c: shr r12, 0x15
    r12 = t84;

    // 0x180ec23a0: and r12, rdi
    r12 = t85;

    // 0x180ec23a3: mov rcx, r15
    rcx = v4371;

    // 0x180ec23a6: imul rcx, r12
    rcx = t86;

    // 0x180ec23b1: shl rcx, 0x15
    rcx = t87;

    // 0x180ec23b5: add rcx, rsi
    rcx = t88;

    // 0x180ec23b8: mov r10, r11
    r10 = v4360;

    // 0x180ec23bb: shr r10, 0x15
    r10 = t89;

    // 0x180ec23bf: and r10, rdi
    r10 = t90;

    // 0x180ec23c2: mov rsi, r10
    rsi = v4480;

    // 0x180ec23c5: imul rsi, rax
    rsi = t91;

    // 0x180ec23cd: shl rsi, 0x15
    rsi = t92;

    // 0x180ec23d1: add rsi, rcx
    rsi = t93;

    // 0x180ec23de: and rcx, rax
    rcx = t94;

    // 0x180ec23e8: and rax, rsi
    rax = t95;

    // 0x180ec23f2: lea r9d, [rsi + r14]
    r9 = t96;

    // 0x180ec23f6: or esi, r14d
    rsi = t97;

    // 0x180ec23f9: mov r13, r14
    r13 = v4207;

    // 0x180ec2403: mov edi, r9d
    rdi = t96;

    // 0x180ec240e: and edx, eax
    rdx = t98;

    // 0x180ec2410: and edi, eax
    rdi = t99;

    // 0x180ec2481: seta al
    rax = t100;

    // 0x180ec248c: seta al
    rax = t101;

    // 0x180ec2492: mov rax, r8
    rax = v4412;

    // 0x180ec2495: shr rax, 0x2a
    rax = t102;

    // 0x180ec2499: mov r8, rax
    r8 = v4828;

    // 0x180ec24a1: and r8, rcx
    r8 = t103;

    // 0x180ec24a4: imul r8, r15
    r8 = t104;

    // 0x180ec24a8: mov r14, r10
    r14 = v4480;

    // 0x180ec24ab: imul r10, rax
    r10 = t105;

    // 0x180ec24af: shr eax, 0x15
    rax = t106;

    // 0x180ec24b2: imul rax, r11
    rax = t107;

    // 0x180ec24b6: mov r13, qword ptr [rbp - 0xf0]
    r13 = v4539;

    // 0x180ec24bd: mov rcx, r13
    rcx = v4868;

    // 0x180ec24c0: shr rcx, 0x1d
    rcx = t108;

    // 0x180ec24cb: imul r14, r12
    r14 = t109;

    // 0x180ec24cf: mov r11, qword ptr [rbp - 0x120]
    r11 = v4441;

    // 0x180ec24d6: shr r11, 0x15
    r11 = t110;

    // 0x180ec24df: mov edi, edx
    rdi = t98;

    // 0x180ec24e1: mov esi, edx
    rsi = t98;

    // 0x180ec24e3: shr esi, 0xd
    rsi = t111;

    // 0x180ec24e6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4160;

    // 0x180ec24ea: shr rcx, 0x3a
    rcx = t112;

    // 0x180ec24ee: mov edx, dword ptr [rbp - 0x6c]
    rdx = t79;

    // 0x180ec24f3: sete r15b
    r15 = t113;

    // 0x180ec24f7: and bl, r15b
    rbx = t114;

    // 0x180ec24fa: add bl, cl
    rbx = t115;

    // 0x180ec24fe: sbb bl, 0
    rbx = t115;

    // 0x180ec2501: movzx edx, bl
    rdx = t116;

    // 0x180ec2504: shl edx, 0x10
    rdx = t117;

    // 0x180ec2507: or edx, esi
    rdx = t118;

    // 0x180ec2509: and edx, 0x3fffff
    rdx = t119;

    // 0x180ec2514: and rcx, rdx
    rcx = t120;

    // 0x180ec2517: imul rcx, qword ptr [rbp - 0x130]
    rcx = t121;

    // 0x180ec251f: imul r12, rdx
    r12 = t122;

    // 0x180ec2523: shr edx, 0x15
    rdx = t123;

    // 0x180ec2526: imul rdx, qword ptr [rbp - 0x110]
    rdx = t124;

    // 0x180ec252e: add rax, r10
    rax = t125;

    // 0x180ec2531: add rax, r12
    rax = t126;

    // 0x180ec2534: add rax, rdx
    rax = t127;

    // 0x180ec2537: add r14, r8
    r14 = t128;

    // 0x180ec253a: add r14, r11
    r14 = t129;

    // 0x180ec253d: shl rax, 0x15
    rax = t130;

    // 0x180ec2541: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4521;

    // 0x180ec254f: adc r14, qword ptr [rbp - 0x10]
    r14 = t131;

    // 0x180ec2556: adc r14, rcx
    r14 = t132;

    // 0x180ec2559: add r14, rax
    r14 = t133;

    // 0x180ec2563: mov eax, r14d
    rax = t134;

    // 0x180ec2566: shl eax, 0xd
    rax = t135;

    // 0x180ec2569: mov r11, qword ptr [rbp - 0x118]
    r11 = v4872;

    // 0x180ec2570: or r11d, eax
    r11 = t136;

    // 0x180ec2573: mov rax, qword ptr [rbp - 0x18]
    rax = v4738;

    // 0x180ec2577: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4789;

    // 0x180ec257b: lea r10d, [rcx + rax]
    r10 = t137;

    // 0x180ec257f: or eax, r11d
    rax = t136;

    // 0x180ec2582: add eax, dword ptr [rbp - 4]
    rax = t138;

    // 0x180ec2589: mov r8d, r10d
    r8 = t137;

    // 0x180ec258c: sub r8d, eax
    r8 = t139;

    // 0x180ec258f: add r8d, r11d
    r8 = t140;

    // 0x180ec2592: mov rax, qword ptr [rbp - 0x140]
    rax = v4720;

    // 0x180ec2599: lea r14d, [rax + r8*2]
    r14 = t141;

    // 0x180ec25a2: and r14d, edx
    r14 = t142;

    // 0x180ec25ac: shl r14d, 4
    r14 = t143;

    // 0x180ec25b0: mov ecx, r8d
    rcx = t140;

    // 0x180ec25b3: shr ecx, 0xd
    rcx = t144;

    // 0x180ec25b6: mov esi, ecx
    rsi = t144;

    // 0x180ec25b8: shl ecx, 0x12
    rcx = t145;

    // 0x180ec25bb: or ecx, r14d
    rcx = t146;

    // 0x180ec25be: mov r15d, ecx
    r15 = t146;

    // 0x180ec25c1: or ecx, r9d
    rcx = t146;

    // 0x180ec25c4: mov rbx, rcx
    rbx = v5274;

    // 0x180ec25cc: and r15d, ecx
    r15 = t147;

    // 0x180ec25cf: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4686;

    // 0x180ec25d5: mov r12d, r8d
    r12 = t140;

    // 0x180ec25dd: and r12d, eax
    r12 = t148;

    // 0x180ec25e0: and esi, edx
    rsi = t149;

    // 0x180ec25f6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3863;

    // 0x180ec2608: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4221;

    // 0x180ec2610: mov rdx, rbx
    rdx = v5281;

    // 0x180ec2613: adc edx, 0
    rdx = t146;

    // 0x180ec2622: mov ebx, edx
    rbx = t146;

    // 0x180ec2624: and ebx, ecx
    rbx = t150;

    // 0x180ec2626: mov ecx, edx
    rcx = t146;

    // 0x180ec2628: shl ecx, 0x1c
    rcx = t151;

    // 0x180ec262b: or ecx, edi
    rcx = t151;

    // 0x180ec262d: mov rdx, rsi
    rdx = v5367;

    // 0x180ec2630: lea r13d, [rcx + rsi]
    r13 = t151;

    // 0x180ec2634: add esi, ecx
    rsi = t151;

    // 0x180ec2636: add esi, 8
    rsi = t152;

    // 0x180ec2639: mov rdi, rdx
    rdi = v5419;

    // 0x180ec2643: mov edx, ecx
    rdx = t151;

    // 0x180ec2645: and edx, 0x1ffffff0
    rdx = t153;

    // 0x180ec2650: and r13d, eax
    r13 = t154;

    // 0x180ec2657: and esi, eax
    rsi = t155;

    // 0x180ec2662: seta cl
    rcx = t156;

    // 0x180ec2668: lea edx, [rcx + rdi]
    rdx = t157;

    // 0x180ec266e: adc edi, ecx
    rdi = t158;

    // 0x180ec2670: mov edx, ebx
    rdx = t150;

    // 0x180ec2672: shr edx, 1
    rdx = t159;

    // 0x180ec2674: shr r8d, 0x17
    r8 = t160;

    // 0x180ec2678: and r8d, 0xf
    r8 = t161;

    // 0x180ec2682: seta r13b
    r13 = t162;

    // 0x180ec2689: adc r13d, r8d
    r13 = t163;

    // 0x180ec268c: mov r8d, r12d
    r8 = t148;

    // 0x180ec268f: shr r8d, 0x1b
    r8 = t164;

    // 0x180ec2693: mov r9, qword ptr [rbp - 0x88]
    r9 = v4207;

    // 0x180ec269e: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5120;

    // 0x180ec26a5: mov r14d, ebx
    r14 = t165;

    // 0x180ec26a8: shr r14d, 0x10
    r14 = t166;

    // 0x180ec26ac: mov ebx, r14d
    rbx = t166;

    // 0x180ec26af: or bl, r9b
    rbx = t167;

    // 0x180ec26b2: add r10d, r11d
    r10 = t168;

    // 0x180ec26b5: and r10d, eax
    r10 = t169;

    // 0x180ec26bc: seta r15b
    r15 = t170;

    // 0x180ec26c0: mov rax, qword ptr [rbp - 0x48]
    rax = v4789;

    // 0x180ec26c4: add r11d, eax
    r11 = t171;

    // 0x180ec26ce: sete r11b
    r11 = t172;

    // 0x180ec26d2: and al, r11b
    rax = t173;

    // 0x180ec26d5: or al, r15b
    rax = t174;

    // 0x180ec26d8: mov r11, rax
    r11 = v5698;

    // 0x180ec26de: seta al
    rax = t175;

    // 0x180ec26e8: sete r10b
    r10 = t176;

    // 0x180ec26ec: add r14b, r9b
    r14 = t177;

    // 0x180ec26ef: add r14b, r11b
    r14 = t178;

    // 0x180ec26f2: mov r9d, dword ptr [rbp - 4]
    r9 = t179;

    // 0x180ec26f6: and r9b, r10b
    r9 = t180;

    // 0x180ec26f9: or r9b, al
    r9 = t181;

    // 0x180ec26fc: add r9b, bl
    r9 = t182;

    // 0x180ec26ff: sub r14b, r9b
    r14 = t183;

    // 0x180ec2702: shl r14b, 2
    r14 = t184;

    // 0x180ec2706: or r8b, r14b
    r8 = t185;

    // 0x180ec2709: movzx eax, r8b
    rax = t186;

    // 0x180ec2710: mov r8d, eax
    r8 = t186;

    // 0x180ec2713: shl r8d, 4
    r8 = t187;

    // 0x180ec2717: add r8d, r13d
    r8 = t188;

    // 0x180ec271a: mov r14d, r8d
    r14 = t188;

    // 0x180ec271d: mov r10, r8
    r10 = v5811;

    // 0x180ec2727: shl r14d, 0x1b
    r14 = t189;

    // 0x180ec272b: or r14d, edx
    r14 = t190;

    // 0x180ec272e: add edi, r14d
    rdi = t191;

    // 0x180ec2731: mov edx, edi
    rdx = t191;

    // 0x180ec2733: shl rdi, 0x1d
    rdi = t192;

    // 0x180ec2737: or rsi, rdi
    rsi = t193;

    // 0x180ec273a: mov r8, qword ptr [rbp - 0x98]
    r8 = v5419;

    // 0x180ec2745: mov edi, r10d
    rdi = t188;

    // 0x180ec2748: shr edi, 2
    rdi = t194;

    // 0x180ec274b: add dil, r8b
    rdi = t195;

    // 0x180ec274e: mov ebx, r14d
    rbx = t190;

    // 0x180ec2756: and ebx, eax
    rbx = t196;

    // 0x180ec2758: and edx, eax
    rdx = t197;

    // 0x180ec275a: mov r12d, dword ptr [rbp - 0x28]
    r12 = t157;

    // 0x180ec275e: add r14d, r12d
    r14 = t198;

    // 0x180ec2761: mov r8d, r14d
    r8 = t198;

    // 0x180ec2764: and r8d, eax
    r8 = t199;

    // 0x180ec2774: sete r9b
    r9 = t200;

    // 0x180ec2778: and cl, r9b
    rcx = t201;

    // 0x180ec277e: seta r9b
    r9 = t202;

    // 0x180ec2782: or r9b, cl
    r9 = t203;

    // 0x180ec2788: lea eax, [r9 + rdi]
    rax = t204;

    // 0x180ec278f: adc r9b, dil
    r9 = t205;

    // 0x180ec2792: movzx ecx, r9b
    rcx = t206;

    // 0x180ec2796: shl rcx, 0x3a
    rcx = t207;

    // 0x180ec27a4: and rsi, r8
    rsi = t208;

    // 0x180ec27ae: sub rsi, rax
    rsi = t209;

    // 0x180ec27b1: add rsi, rcx
    rsi = t210;

    // 0x180ec27b4: mov r9, qword ptr [rbp - 0x58]
    r9 = v3537;

    // 0x180ec27bc: mov r11, qword ptr [rbp - 0x50]
    r11 = v3266;

    // 0x180ec27c0: add rsi, r11
    rsi = v6048;

    // 0x180ec27c3: mov r10, qword ptr [rbp - 0x68]
    r10 = v2853;

    // 0x180ec27cb: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4072;

    // 0x180ec27de: mov rdx, rdi
    rdx = v6064;

    // 0x180ec27e1: mov rbx, rdi
    rbx = v6064;

    // 0x180ec2812: mov rdx, rax
    rdx = v6024;

    // 0x180ec2818: add r12, rcx
    r12 = v6184;

    // 0x180ec281f: add r12, r11
    r12 = v6048;

    // 0x180ec2822: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3506;

    // 0x180ec2831: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x180ec2835: sub rdx, rax
    rdx = t211;

    // 0x180ec283f: sub rax, rdi
    rax = t212;

    // 0x180ec2859: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5352;

    // 0x180ec286c: mov r8, rsi
    r8 = v6270;

    // 0x180ec286f: mov r9, rsi
    r9 = v6270;

    // 0x180ec2876: mov rsi, rcx
    rsi = v6287;

    // 0x180ec2879: mov r15, rcx
    r15 = v6287;

    // 0x180ec28a0: or rax, rdi
    rax = v6404;

    // 0x180ec28ae: mov r10, r9
    r10 = v6323;

    // 0x180ec28b1: mov r13, r9
    r13 = v6323;

    // 0x180ec28bf: mov rdi, r15
    rdi = v6334;

    // 0x180ec290c: or rax, rcx
    rax = v6559;

    // 0x180ec2919: mov rdi, rax
    rdi = v6575;

    // 0x180ec291c: xor rdi, rsi
    rdi = v6582;

    // 0x180ec2923: mov rcx, rdi
    rcx = v6593;

    // 0x180ec292a: mov r9, rdi
    r9 = v6593;

    // 0x180ec293b: mov r11, r9
    r11 = v6629;

    // 0x180ec2948: mov rdi, rax
    rdi = v6575;

    // 0x180ec294b: xor rdi, rsi
    rdi = v6635;

    // 0x180ec2952: mov rcx, rdi
    rcx = v6646;

    // 0x180ec2959: mov r9, rdi
    r9 = v6646;

    // 0x180ec296d: mov rbx, r11
    rbx = v6633;

    // 0x180ec2987: mov r9, rax
    r9 = v6575;

    // 0x180ec2991: xor r9, rsi
    r9 = v6704;

    // 0x180ec2998: mov rcx, r9
    rcx = v6726;

    // 0x180ec299f: mov r11, r9
    r11 = v6726;

    // 0x180ec29c6: or rcx, rdi
    rcx = v6697;

    // 0x180ec29d7: xor rax, rdi
    rax = v6809;

    // 0x180ec29de: mov rcx, rax
    rcx = v6818;

    // 0x180ec29e5: mov r11, rax
    r11 = v6818;

    // 0x180ec2a17: or rcx, qword ptr [rbp - 0x38]
    rcx = v6879;

    // 0x180ec2a1b: imul rdx, rcx
    rdx = v6227;

    // 0x180ec2a1f: mov rsi, rcx
    rsi = v6897;

    // 0x180ec2a26: add rdx, qword ptr [rbp - 0x20]
    rdx = t213;

    // 0x180ec2a2a: mov r11, qword ptr [rbp - 0x68]
    r11 = v2853;

    // 0x180ec2a49: mov r9, r8
    r9 = v6963;

    // 0x180ec2a50: or rcx, r9
    rcx = v6939;

    // 0x180ec2a6c: mov rbx, r15
    rbx = v6566;

    // 0x180ec2a72: or rcx, rdi
    rcx = v7022;

    // 0x180ec2a89: imul rdi, rsi
    rdi = v7038;

    // 0x180ec2aa4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4059;

    // 0x180ec2aab: lea r8d, [rdi + 0x38]
    r8 = t214;

    // 0x180ec2ab4: and r8d, eax
    r8 = t215;

    // 0x180ec2ab7: mov rdx, rdi
    rdx = v7089;

    // 0x180ec2aba: mov rax, rdi
    rax = v7089;

    // 0x180ec2abd: shr rdx, 0x17
    rdx = t216;

    // 0x180ec2ac7: setb dil
    rdi = t217;

    // 0x180ec2acb: add edx, edi
    rdx = t218;

    // 0x180ec2acd: mov r9, rdx
    r9 = v7133;

    // 0x180ec2ad0: shl r9, 0x17
    r9 = t219;

    // 0x180ec2ad4: or r8, r9
    r8 = t220;

    // 0x180ec2ad7: mov r9, rax
    r9 = v7106;

    // 0x180ec2ada: shr r9, 0x2e
    r9 = t221;

    // 0x180ec2ae7: sete r10b
    r10 = t222;

    // 0x180ec2aeb: and r10d, edi
    r10 = t223;

    // 0x180ec2aee: add r10d, r9d
    r10 = t224;

    // 0x180ec2af1: shl r10, 0x2e
    r10 = t225;

    // 0x180ec2aff: and r8, rax
    r8 = t226;

    // 0x180ec2b02: or r8, r10
    r8 = t227;

    // 0x180ec2b05: shl r14, 0x1d
    r14 = t228;

    // 0x180ec2b09: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5466;

    // 0x180ec2b0d: or rcx, r14
    rcx = t229;

    // 0x180ec2b10: movzx eax, byte ptr [rbp - 0x48]
    rax = t230;

    // 0x180ec2b14: shl rax, 0x3a
    rax = t231;

    // 0x180ec2b18: and rcx, rbx
    rcx = t232;

    // 0x180ec2b1b: or rcx, rax
    rcx = t233;

    // 0x180ec2b22: mov r14, rcx
    r14 = v7255;

    // 0x180ec2b25: sub r14, r8
    r14 = t234;

    // 0x180ec2b28: mov rcx, r15
    rcx = v7081;

    // 0x180ec2b5a: mov r11, rsi
    r11 = v7087;

    // 0x180ec2b89: or rax, r15
    rax = v7422;

    // 0x180ec2bda: or rax, rcx
    rax = v7549;

    // 0x180ec2be7: mov r9, rax
    r9 = v7563;

    // 0x180ec2bea: xor r9, rdi
    r9 = v7570;

    // 0x180ec2bf1: mov rcx, r9
    rcx = v7581;

    // 0x180ec2bf8: mov rdx, r9
    rdx = v7581;

    // 0x180ec2c13: mov r9, rax
    r9 = v7563;

    // 0x180ec2c16: xor r9, rdi
    r9 = v7621;

    // 0x180ec2c1d: mov rcx, r9
    rcx = v7632;

    // 0x180ec2c24: mov r10, r9
    r10 = v7632;

    // 0x180ec2c61: mov r9, rax
    r9 = v7563;

    // 0x180ec2c64: xor r9, rdi
    r9 = v7711;

    // 0x180ec2c6b: mov rcx, r9
    rcx = v7722;

    // 0x180ec2c72: mov r10, r9
    r10 = v7722;

    // 0x180ec2c99: mov r11, rdi
    r11 = v7786;

    // 0x180ec2cb1: mov r9, rax
    r9 = v7563;

    // 0x180ec2cb4: xor r9, rdi
    r9 = v7805;

    // 0x180ec2cbb: mov rcx, r9
    rcx = v7816;

    // 0x180ec2cc2: mov r10, r9
    r10 = v7816;

    // 0x180ec2cfe: sub rdi, qword ptr [rbp - 0x10]
    rdi = t235;

    // 0x180ec2d0b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6897;

    // 0x180ec2d12: imul rdi, rsi
    rdi = v7904;

    // 0x180ec2d16: add rdi, r14
    rdi = t236;

    // 0x180ec2d19: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2853;

    // 0x180ec2d2f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2794;

    // 0x180ec2d36: mov r8, rsi
    r8 = v7963;

    // 0x180ec2d39: xor r8, rdi
    r8 = v7961;

    // 0x180ec2d40: mov rcx, r8
    rcx = v7974;

    // 0x180ec2d47: mov r11, r8
    r11 = v7974;

    // 0x180ec2d5b: mov r10, rsi
    r10 = v7963;

    // 0x180ec2d5e: mov r15, rsi
    r15 = v7963;

    // 0x180ec2d61: xor r10, r9
    r10 = v8003;

    // 0x180ec2d68: mov rcx, r10
    rcx = v8016;

    // 0x180ec2d6f: mov rsi, r10
    rsi = v8016;

    // 0x180ec2d91: mov r9, r15
    r9 = v8007;

    // 0x180ec2d94: xor r9, r8
    r9 = v8067;

    // 0x180ec2d9b: mov rcx, r9
    rcx = v8078;

    // 0x180ec2da2: mov rdi, r9
    rdi = v8078;

    // 0x180ec2dc0: mov r9, r15
    r9 = v8007;

    // 0x180ec2dc3: xor r9, r8
    r9 = v8125;

    // 0x180ec2dca: mov rcx, r9
    rcx = v8136;

    // 0x180ec2dd1: mov r10, r9
    r10 = v8136;

    // 0x180ec2e31: mov r10, r15
    r10 = v8007;

    // 0x180ec2e34: xor r10, rdi
    r10 = v8256;

    // 0x180ec2e3b: mov rcx, r10
    rcx = v8267;

    // 0x180ec2e42: mov r11, r10
    r11 = v8267;

    // 0x180ec2e84: mov rdi, r14
    rdi = v7959;

    // 0x180ec2e8b: mov r9, r14
    r9 = v7959;

    // 0x180ec2ef8: sub r12, r8
    r12 = v8544;

    // 0x180ec2eff: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3138;

    // 0x180ec2f10: xor rsi, r10
    rsi = v8560;

    // 0x180ec2f17: mov rcx, rsi
    rcx = v8569;

    // 0x180ec2f1e: mov rdi, rsi
    rdi = v8569;

    // 0x180ec2f28: add r12, r8
    r12 = v8356;

    // 0x180ec2f2e: mov r9, rdi
    r9 = v8606;

    // 0x180ec2f3b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2809;

    // 0x180ec2f4f: xor rax, rdi
    rax = v8626;

    // 0x180ec2f56: mov rcx, rax
    rcx = v8635;

    // 0x180ec2f5d: mov r11, rax
    r11 = v8635;

    // 0x180ec2f96: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7068;

    // 0x180ec2f9a: mov rdx, rdi
    rdx = v8720;

    // 0x180ec2f9d: xor rdx, rax
    rdx = v8718;

    // 0x180ec2fa4: mov rcx, rdx
    rcx = v8731;

    // 0x180ec2fab: mov r14, rdx
    r14 = v8731;

    // 0x180ec2fc0: mov r13, r9
    r13 = v8764;

    // 0x180ec2fdb: mov rsi, rdi
    rsi = v8720;

    // 0x180ec2fde: xor rsi, rdx
    rsi = v8795;

    // 0x180ec2fe5: mov rcx, rsi
    rcx = v8806;

    // 0x180ec2fec: mov rax, rsi
    rax = v8806;

    // 0x180ec3011: sub r9, r12
    r9 = v8864;

    // 0x180ec3018: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3537;

    // 0x180ec3022: sub r13, r12
    r13 = v8771;

    // 0x180ec3025: sub r13, r9
    r13 = v8898;

    // 0x180ec3039: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7914;

    // 0x180ec3043: sub r13, r8
    r13 = v8906;

    // 0x180ec3083: mov rdx, rdi
    rdx = v8720;

    // 0x180ec3086: xor rdi, rax
    rdi = v9011;

    // 0x180ec308d: mov rcx, rdi
    rcx = v9022;

    // 0x180ec3094: mov r15, rdi
    r15 = v9022;

    // 0x180ec30ca: mov r15, rdx
    r15 = v9013;

    // 0x180ec30cd: xor r15, rbx
    r15 = v9094;

    // 0x180ec30d4: mov rcx, r15
    rcx = v9105;

    // 0x180ec30db: mov rdi, r15
    rdi = v9105;

    // 0x180ec3122: mov rax, rdx
    rax = v9013;

    // 0x180ec3125: xor rax, rdi
    rax = v9204;

    // 0x180ec312c: mov rcx, rax
    rcx = v9215;

    // 0x180ec3133: mov rdx, rax
    rdx = v9215;

    // 0x180ec314e: mov rdi, rdx
    rdi = v9255;

    // 0x180ec3151: sub rdi, r12
    rdi = v9273;

    // 0x180ec3154: sub rdi, r9
    rdi = v9275;

    // 0x180ec3157: sub rdi, r8
    rdi = v9283;

    // 0x180ec315a: sub rdi, r10
    rdi = v9291;

    // 0x180ec3167: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6575;

    // 0x180ec316e: xor rdx, rsi
    rdx = v9307;

    // 0x180ec3175: mov rcx, rdx
    rcx = v9318;

    // 0x180ec317c: mov rax, rdx
    rax = v9318;

    // 0x180ec319e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8666;

    // 0x180ec31b2: mov rbx, rcx
    rbx = v9391;

    // 0x180ec31b9: sub rax, r10
    rax = v9381;

    // 0x180ec31bc: sub rax, r14
    rax = v9415;

    // 0x180ec31cc: add r12, qword ptr [rbp - 0x188]
    r12 = v3981;

    // 0x180ec31d3: add r12, r9
    r12 = v9441;

    // 0x180ec31d6: add r12, r8
    r12 = v9449;

    // 0x180ec31d9: add r12, r10
    r12 = v9457;

    // 0x180ec31dc: add r12, r14
    r12 = v9465;

    // 0x180ec31df: mov rax, qword ptr [rbp - 0xf8]
    rax = v6879;

    // 0x180ec31e6: mov r8, qword ptr [rbp - 0x58]
    r8 = v8880;

    // 0x180ec31f1: mov r9, rax
    r9 = v9485;

    // 0x180ec3205: add r12, rcx
    r12 = v9511;

    // 0x180ec3216: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3994;

    // 0x180ec321d: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7081;

    // 0x180ec3224: sub rdx, rdi
    rdx = v9545;

    // 0x180ec3239: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6272;

    // 0x180ec3261: imul rax, rdx
    rax = v9549;

    // 0x180ec3265: add rax, rdi
    rax = v9639;

    // 0x180ec326f: mov rdi, rbx
    rdi = v9402;

    // 0x180ec3272: or rdi, r8
    rdi = v9483;

    // 0x180ec3275: or rdi, qword ptr [rbp - 0x20]
    rdi = v8930;

    // 0x180ec327d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4020;

    // 0x180ec32a0: imul rdx, rsi
    rdx = t237;

    // 0x180ec32a4: mov r12, qword ptr [rbp - 0x40]
    r12 = v7068;

    // 0x180ec32af: lea ecx, [r12 + rdx]
    rcx = t238;

    // 0x180ec32b3: mov r10d, ecx
    r10 = t238;

    // 0x180ec32b6: sub ecx, eax
    rcx = t238;

    // 0x180ec32b8: mov rax, r12
    rax = v9723;

    // 0x180ec32bf: mov r8, rdx
    r8 = v9719;

    // 0x180ec32c2: shr r8, 0x1c
    r8 = t239;

    // 0x180ec32c9: add rdi, rsi
    rdi = v9689;

    // 0x180ec32d6: and r10d, esi
    r10 = t240;

    // 0x180ec32d9: and ecx, esi
    rcx = t241;

    // 0x180ec32db: mov rax, r12
    rax = v9723;

    // 0x180ec32e8: mov r11, rdx
    r11 = v9719;

    // 0x180ec32eb: shr r11, 0x1d
    r11 = t242;

    // 0x180ec32ef: add eax, r11d
    rax = t243;

    // 0x180ec32f7: seta sil
    rsi = t244;

    // 0x180ec3303: add eax, esi
    rax = t245;

    // 0x180ec3305: mov r15d, eax
    r15 = t245;

    // 0x180ec3308: sub eax, r8d
    rax = t245;

    // 0x180ec330b: sub eax, ebx
    rax = t245;

    // 0x180ec330d: mov r13d, eax
    r13 = t245;

    // 0x180ec3310: shl rax, 0x1d
    rax = t246;

    // 0x180ec3314: or rcx, rax
    rcx = t247;

    // 0x180ec3317: mov rax, r12
    rax = v9723;

    // 0x180ec331e: mov r10, rdx
    r10 = v9719;

    // 0x180ec3321: shr rdx, 0x39
    rdx = t248;

    // 0x180ec332c: and r15d, eax
    r15 = t249;

    // 0x180ec332f: and r13d, eax
    r13 = t250;

    // 0x180ec3332: mov rax, r12
    rax = v9723;

    // 0x180ec3339: shr r10, 0x3a
    r10 = t251;

    // 0x180ec3340: seta r9b
    r9 = t252;

    // 0x180ec3344: add r11d, esi
    r11 = t253;

    // 0x180ec334e: sete r11b
    r11 = t254;

    // 0x180ec3352: and sil, r11b
    rsi = t255;

    // 0x180ec3355: or sil, r9b
    rsi = t256;

    // 0x180ec3378: add r10b, al
    r10 = v9980;

    // 0x180ec337b: add r10b, sil
    r10 = t257;

    // 0x180ec337e: sub r10b, bl
    r10 = t257;

    // 0x180ec339d: and rcx, rdx
    rcx = t258;

    // 0x180ec33a0: sub rcx, qword ptr [rbp - 0xe8]
    rcx = t259;

    // 0x180ec33a7: movzx edx, r10b
    rdx = t260;

    // 0x180ec33ab: shl rdx, 0x3a
    rdx = t261;

    // 0x180ec33af: add rcx, rdx
    rcx = t262;

    // 0x180ec33b2: add rcx, rax
    rcx = v10144;

    // 0x180ec33ba: add rcx, rdi
    rcx = v9780;

    // 0x180ec33c4: mov rax, qword ptr [rbp - 0x30]
    rax = v8422;

    // 0x180ec33cc: mov r9, qword ptr [rbp - 0x80]
    r9 = v8448;

    // 0x180ec33d8: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v8409;

    // 0x180ec33e4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7959;

    // 0x180ec3429: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8491;

    // 0x180ec3477: or rax, rdi
    rax = v10299;

    // 0x180ec350d: or rax, r10
    rax = v10740;

    // 0x180ec3510: mov r14, qword ptr [rbp - 0x50]
    r14 = v8526;

    // 0x180ec351d: mov r13, qword ptr [rbp - 0xc8]
    r13 = v8846;

    // 0x180ec3524: or rcx, r13
    rcx = v10765;

    // 0x180ec3527: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v4033;

    // 0x180ec352e: sub rdi, rax
    rdi = t263;

    // 0x180ec3531: imul rdi, rcx
    rdi = v10778;

    // 0x180ec3535: add rdi, rax
    rdi = t264;

    // 0x180ec3542: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6575;

    // 0x180ec3549: mov rdx, rsi
    rdx = v10800;

    // 0x180ec354c: xor rdx, rax
    rdx = v10798;

    // 0x180ec3553: mov rcx, rdx
    rcx = v10811;

    // 0x180ec355a: mov rbx, rdx
    rbx = v10811;

    // 0x180ec3575: mov rdx, rsi
    rdx = v10800;

    // 0x180ec3578: xor rdx, rax
    rdx = v10851;

    // 0x180ec357f: mov rcx, rdx
    rcx = v10862;

    // 0x180ec3582: mov rsi, rdx
    rsi = v10862;

    // 0x180ec3597: mov rax, rbx
    rax = v10847;

    // 0x180ec35b4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5419;

    // 0x180ec35bf: sub rsi, rdi
    rsi = t265;

    // 0x180ec35c2: mov r8, qword ptr [rbp - 0x58]
    r8 = v8880;

    // 0x180ec35ca: sub rax, rdi
    rax = t265;

    // 0x180ec35cd: sub rcx, rdi
    rcx = t266;

    // 0x180ec35d0: add rdi, rsi
    rdi = v10790;

    // 0x180ec35d3: sub rax, rsi
    rax = v10942;

    // 0x180ec35d6: sub rcx, rsi
    rcx = v10950;

    // 0x180ec35d9: mov r10, qword ptr [rbp - 0x48]
    r10 = v9391;

    // 0x180ec35e1: add rdi, rax
    rdi = v10958;

    // 0x180ec35e4: sub rcx, rax
    rcx = v10974;

    // 0x180ec35f1: add rax, rcx
    rax = t267;

    // 0x180ec35f4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9485;

    // 0x180ec35fc: add rax, rdi
    rax = v10988;

    // 0x180ec3606: mov rax, qword ptr [rbp - 0xa0]
    rax = v5352;

    // 0x180ec360d: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v4046;

    // 0x180ec3614: sub rax, rcx
    rax = t268;

    // 0x180ec361b: add rax, rcx
    rax = v11041;

    // 0x180ec3625: mov rax, qword ptr [rbp - 0x1c8]
    rax = v6323;

    // 0x180ec362c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4059;

    // 0x180ec3633: sub rax, rcx
    rax = t269;

    // 0x180ec3636: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9671;

    // 0x180ec363a: or rdi, rsi
    rdi = v11014;

    // 0x180ec3641: add rdi, rcx
    rdi = v11076;

    // 0x180ec364b: mov r12, r8
    r12 = v10936;

    // 0x180ec3654: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v4087;

    // 0x180ec365b: mov r8, qword ptr [rbp - 0x40]
    r8 = v7068;

    // 0x180ec3662: mov rax, rsi
    rax = v11014;

    // 0x180ec3665: mov r15, rsi
    r15 = v11014;

    // 0x180ec3668: or rax, r10
    rax = v10982;

    // 0x180ec366b: or rdi, rax
    rdi = v11145;

    // 0x180ec3672: add rdi, rcx
    rdi = v11129;

    // 0x180ec367c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5120;

    // 0x180ec3683: shl r9, 0x2a
    r9 = t270;

    // 0x180ec3687: add r9, qword ptr [rbp - 0xf0]
    r9 = t271;

    // 0x180ec3698: imul rdi, r9
    rdi = t272;

    // 0x180ec369c: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v4100;

    // 0x180ec36a3: sub rdi, r8
    rdi = t273;

    // 0x180ec36aa: lea rcx, [rdi + r8]
    rcx = v11205;

    // 0x180ec36b8: imul r8, rsi
    r8 = t274;

    // 0x180ec36c6: imul rsi, r9
    rsi = t275;

    // 0x180ec36ca: sub rsi, rcx
    rsi = t276;

    // 0x180ec36d1: add rdi, rsi
    rdi = v11241;

    // 0x180ec36d4: sub r8, rdi
    r8 = v11223;

    // 0x180ec36e1: imul rdi, r9
    rdi = t277;

    // 0x180ec36e5: sub rdi, rcx
    rdi = t278;

    // 0x180ec36e8: sub r9, rcx
    r9 = t279;

    // 0x180ec36eb: add rcx, rsi
    rcx = v11219;

    // 0x180ec36ee: sub rdi, rsi
    rdi = v11267;

    // 0x180ec36f1: sub r9, rsi
    r9 = v11275;

    // 0x180ec36f4: mov rsi, r8
    rsi = v11253;

    // 0x180ec36f7: mov r11, qword ptr [rbp - 0x20]
    r11 = v8930;

    // 0x180ec36ff: add rcx, rsi
    rcx = v11283;

    // 0x180ec3702: sub rdi, rsi
    rdi = v11291;

    // 0x180ec3705: mov r8, rsi
    r8 = v11311;

    // 0x180ec3708: mov rsi, r9
    rsi = v11299;

    // 0x180ec370b: sub rsi, r8
    rsi = v11333;

    // 0x180ec3712: add rcx, rdi
    rcx = v11315;

    // 0x180ec3715: sub rsi, rdi
    rsi = v11335;

    // 0x180ec371c: add rsi, rcx
    rsi = v11347;

    // 0x180ec3726: mov rcx, r12
    rcx = v11120;

    // 0x180ec3729: mov r9, qword ptr [rbp - 0x150]
    r9 = v4113;

    // 0x180ec3750: add rcx, r9
    rcx = v11388;

    // 0x180ec375d: imul r8, r9
    r8 = t280;

    // 0x180ec3761: imul r9, rdi
    r9 = t281;

    // 0x180ec3765: add r8, rsi
    r8 = v11416;

    // 0x180ec3768: add r9, rsi
    r9 = v11420;

    // 0x180ec376f: add rcx, r8
    rcx = v11406;

    // 0x180ec3772: sub r9, r8
    r9 = v11432;

    // 0x180ec3779: add r9, rcx
    r9 = v11444;

    // 0x180ec3783: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8448;

    // 0x180ec378b: mov rax, qword ptr [rbp - 0x30]
    rax = v8422;

    // 0x180ec378f: or rax, rcx
    rax = v11492;

    // 0x180ec379f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8491;

    // 0x180ec37aa: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2794;

    // 0x180ec37b1: sub rax, r8
    rax = v11503;

    // 0x180ec37b4: add rax, rcx
    rax = v11521;

    // 0x180ec37b7: mov rcx, rax
    rcx = v11529;

    // 0x180ec37ba: mov rax, qword ptr [rbp - 0x1a8]
    rax = v8316;

    // 0x180ec37d1: imul rax, rcx
    rax = v11537;

    // 0x180ec37d5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3138;

    // 0x180ec37e8: mov rsi, qword ptr [rbp - 0x208]
    rsi = v2951;

    // 0x180ec37f8: or rcx, rsi
    rcx = v11574;

    // 0x180ec37fe: mov rsi, qword ptr [rbp - 0x200]
    rsi = v3051;

    // 0x180ec381e: or rcx, rsi
    rcx = v11640;

    // 0x180ec382b: imul rsi, rcx
    rsi = v11663;

    // 0x180ec382f: add rax, r8
    rax = v11559;

    // 0x180ec3848: add rsi, rax
    rsi = v11669;

    // 0x180ec384f: mov rax, qword ptr [rbp - 0x140]
    rax = v5371;

    // 0x180ec3856: shl rax, 0x1c
    rax = t282;

    // 0x180ec385a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5295;

    // 0x180ec385e: or rcx, rax
    rcx = v11716;

    // 0x180ec386b: and rax, rcx
    rax = t283;

    // 0x180ec386e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5811;

    // 0x180ec3875: shl rcx, 0x38
    rcx = t284;

    // 0x180ec3879: or rax, rcx
    rax = t285;

    // 0x180ec3888: imul rbx, rax
    rbx = t286;

    // 0x180ec3894: mov r12, qword ptr [rbp - 0x10]
    r12 = v8666;

    // 0x180ec38a5: imul rsi, rax
    rsi = t287;

    // 0x180ec3908: mov rdi, rdx
    rdi = v11910;

    // 0x180ec391a: mov rax, qword ptr [rbp - 0x40]
    rax = v11695;

    // 0x180ec3930: sub rax, r8
    rax = v11968;

    // 0x180ec3933: add rbx, rax
    rbx = t288;

    // 0x180ec3942: sub rax, rbx
    rax = v11976;

    // 0x180ec394c: add rsi, rax
    rsi = t289;

    // 0x180ec3965: mov rbx, rdi
    rbx = v12058;

    // 0x180ec39c9: mov rcx, rbx
    rcx = v12065;

    // 0x180ec39d2: mov ebx, dword ptr [rbp - 0x148]
    rbx = t142;

    // 0x180ec39d8: imul r12d, ebx
    r12 = t290;

    // 0x180ec39dc: mov esi, ebx
    rsi = t142;

    // 0x180ec39e2: imul ebx, r8d
    rbx = t291;

    // 0x180ec39e6: mov r11d, dword ptr [rbp - 0x6c]
    r11 = t149;

    // 0x180ec39ea: imul r8d, r11d
    r8 = t292;

    // 0x180ec39ee: mov eax, r8d
    rax = t292;

    // 0x180ec39f1: shl eax, 0xe
    rax = t293;

    // 0x180ec39f8: imul esi, r14d
    rsi = t294;

    // 0x180ec39fc: mov edx, esi
    rdx = t294;

    // 0x180ec39fe: shl edx, 0xe
    rdx = t295;

    // 0x180ec3a01: add eax, ebx
    rax = t296;

    // 0x180ec3a03: mov r10d, eax
    r10 = t296;

    // 0x180ec3a06: add eax, edx
    rax = t297;

    // 0x180ec3a08: mov r13d, eax
    r13 = t297;

    // 0x180ec3a0b: add eax, r9d
    rax = t297;

    // 0x180ec3a0e: mov edx, eax
    rdx = t297;

    // 0x180ec3a10: shl rax, 0x1c
    rax = t298;

    // 0x180ec3a14: or rcx, rax
    rcx = v12329;

    // 0x180ec3a28: mov rax, qword ptr [rbp - 0x10]
    rax = v11789;

    // 0x180ec3a3d: and r10d, r15d
    r10 = t299;

    // 0x180ec3a40: and r13d, r15d
    r13 = t300;

    // 0x180ec3a46: and edx, r15d
    rdx = t301;

    // 0x180ec3a4c: imul r14d, r11d
    r14 = t302;

    // 0x180ec3a5e: shr esi, 0xe
    rsi = t303;

    // 0x180ec3a61: shr r8d, 0xe
    r8 = t304;

    // 0x180ec3a75: seta r9b
    r9 = t305;

    // 0x180ec3a79: mov ebx, dword ptr [rbp - 4]
    rbx = t186;

    // 0x180ec3a7c: imul ebx, dword ptr [rbp - 0x10]
    rbx = t306;

    // 0x180ec3a90: add r12d, r11d
    r12 = t290;

    // 0x180ec3a93: add r12d, eax
    r12 = t290;

    // 0x180ec3a9f: adc r12d, r14d
    r12 = t307;

    // 0x180ec3aa2: add r12d, esi
    r12 = t308;

    // 0x180ec3aa7: adc r12d, r8d
    r12 = t309;

    // 0x180ec3aad: mov r14, qword ptr [rbp - 0x178]
    r14 = v2792;

    // 0x180ec3ab4: mov rax, qword ptr [rbp - 0xd8]
    rax = v9519;

    // 0x180ec3abe: mov rax, qword ptr [rbp - 0x138]
    rax = v9643;

    // 0x180ec3ac9: mov rax, qword ptr [rbp - 0xe8]
    rax = v10164;

    // 0x180ec3ad4: mov rax, qword ptr [rbp - 0x98]
    rax = v11020;

    // 0x180ec3ae2: mov rax, qword ptr [rbp - 0xa0]
    rax = v11055;

    // 0x180ec3af0: mov rax, qword ptr [rbp - 0x38]
    rax = v11099;

    // 0x180ec3afb: mov rax, qword ptr [rbp - 0x90]
    rax = v11163;

    // 0x180ec3b09: mov rax, qword ptr [rbp - 0xa8]
    rax = v11367;

    // 0x180ec3b17: mov rax, qword ptr [rbp - 0x150]
    rax = v11464;

    // 0x180ec3b25: adc r12d, r9d
    r12 = t310;

    // 0x180ec3b28: add r12d, dword ptr [rbp - 4]
    r12 = t311;

    // 0x180ec3b2c: add r12d, r15d
    r12 = t311;

    // 0x180ec3b2f: add r12d, ebx
    r12 = t311;

    // 0x180ec3b3c: and rax, qword ptr [rbp - 0x30]
    rax = t312;

    // 0x180ec3b40: shl r12, 0x38
    r12 = t313;

    // 0x180ec3b44: add rax, r12
    rax = t314;

    // 0x180ec3b47: add rax, qword ptr [rbp - 0xd0]
    rax = t315;

    // 0x180ec3b4e: mov r10, qword ptr [rbp - 0x100]
    r10 = v11953;

    // 0x180ec3b55: add r10, qword ptr [rbp - 0x40]
    r10 = v11695;

    // 0x180ec3b59: add r10, qword ptr [rbp - 0xf0]
    r10 = v12804;

    // 0x180ec3b60: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v12034;

    // 0x180ec3b67: sub rax, rcx
    rax = v12794;

    // 0x180ec3b6a: add r10, rcx
    r10 = v12812;

    // 0x180ec3b72: add r10, rax
    r10 = v12830;

    // 0x180ec3b7e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2853;

    // 0x180ec3ba2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6879;

    // 0x180ec3bb3: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7786;

    // 0x180ec3bc4: mov r8, qword ptr [rbp - 0x210]
    r8 = v4139;

    // 0x180ec3bcb: mov rsi, r8
    rsi = v12950;

    // 0x180ec3bd2: mov r9, qword ptr [rbp - 0x218]
    r9 = v4126;

    // 0x180ec3bd9: mov rax, r9
    rax = v12958;

    // 0x180ec3bdf: mov rcx, rax
    rcx = v12962;

    // 0x180ec3be2: mov rdi, rdx
    rdi = v12963;

    // 0x180ec3be5: add rdi, rsi
    rdi = v12954;

    // 0x180ec3c07: add rdx, rsi
    rdx = v12992;

    // 0x180ec3c0a: add rdx, rdi
    rdx = v12981;

    // 0x180ec3c0d: add rax, r9
    rax = v12958;

    // 0x180ec3c28: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4007;

    // 0x180ec3c2f: mov r15, qword ptr [rbp - 0x188]
    r15 = v3981;

    // 0x180ec3c47: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v8338;

    // 0x180ec3c59: sub rdx, rax
    rdx = v13083;

    // 0x180ec3c65: lea r8, [rdi + rsi]
    r8 = v13061;

    // 0x180ec3c76: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v8764;

    // 0x180ec3c7d: mov r9, r13
    r9 = v13111;

    // 0x180ec3c83: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8846;

    // 0x180ec3c8e: sub r9, rsi
    r9 = v13115;

    // 0x180ec3ca3: add rdi, rcx
    rdi = v13065;

    // 0x180ec3ca6: add rdi, rsi
    rdi = v13151;

    // 0x180ec3ca9: add rdi, r8
    rdi = v13159;

    // 0x180ec3cb9: mov r11, qword ptr [rbp - 0x20]
    r11 = v8930;

    // 0x180ec3cbd: imul r9, r11
    r9 = 0x0;

    // 0x180ec3cc1: add rdi, r9
    rdi = v13167;

    // 0x180ec3cd1: add rax, rcx
    rax = v13065;

    // 0x180ec3cd4: add rax, rdx
    rax = v13209;

    // 0x180ec3cd7: add rax, rsi
    rax = v13217;

    // 0x180ec3cda: add rax, r8
    rax = v13225;

    // 0x180ec3cdd: add rax, r9
    rax = v13233;

    // 0x180ec3ced: mov r8, qword ptr [rbp - 0x48]
    r8 = v9391;

    // 0x180ec3cf1: imul r10, r8
    r10 = 0x0;

    // 0x180ec3cf5: add rcx, r10
    rcx = v13251;

    // 0x180ec3d17: add rcx, rax
    rcx = v13290;

    // 0x180ec3d32: add rdx, rax
    rdx = v13306;

    // 0x180ec3d39: add rdx, rcx
    rdx = v13308;

    // 0x180ec3d43: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8201;

    // 0x180ec3d4a: mov rcx, r13
    rcx = v13111;

    // 0x180ec3d68: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v9255;

    // 0x180ec3d72: sub rcx, rax
    rcx = v13375;

    // 0x180ec3d75: mov rsi, rcx
    rsi = v13383;

    // 0x180ec3d88: add rdx, rax
    rdx = v13403;

    // 0x180ec3d9c: add rax, rcx
    rax = v13421;

    // 0x180ec3dcc: add rcx, rdx
    rcx = v13464;

    // 0x180ec3dd4: sub rdx, rcx
    rdx = v13460;

    // 0x180ec3de1: add rsi, rdx
    rsi = v13486;

    // 0x180ec3deb: imul rsi, rbx
    rsi = 0x0;

    // 0x180ec3def: sub rdx, rsi
    rdx = v13478;

    // 0x180ec3dfc: add rdi, rdx
    rdi = v13516;

    // 0x180ec3dff: imul rdi, qword ptr [rbp - 0x58]
    rdi = 0x0;

    // 0x180ec3e04: sub rdx, rdi
    rdx = v13508;

    // 0x180ec3e07: or r11, r8
    r11 = v13259;

    // 0x180ec3e14: add r8, rdx
    r8 = v13545;

    // 0x180ec3e17: imul r11, r8
    r11 = 0x0;

    // 0x180ec3e1b: sub rdx, r11
    rdx = v13530;

    // 0x180ec3e28: add r8, rdx
    r8 = v13567;

    // 0x180ec3e2b: imul r8, qword ptr [rbp - 0x18]
    r8 = 0x0;

    // 0x180ec3e30: add rax, qword ptr [rbp - 0x180]
    rax = v4007;

    // 0x180ec3e37: add rax, rcx
    rax = v13581;

    // 0x180ec3e3a: add rax, rsi
    rax = v13589;

    // 0x180ec3e3d: add rax, rdi
    rax = v13597;

    // 0x180ec3e40: add rax, r11
    rax = v13605;

    // 0x180ec3e43: add rax, r8
    rax = v13613;

    // 0x180ec3e53: add rcx, qword ptr [rbp - 0xd8]
    rcx = 0x1803b2c36;

    // 0x180ec3e5a: mov r12, r14
    r12 = v12617;

    // 0x180ec3e64: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803b2c36: mov rbp, qword ptr [r12 + 0x198]
    rbp = v13265;

    // 0x1803b2c3e: mov rax, qword ptr [r12 + 0x170]
    rax = v12842;

    // 0x1804024c9: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1804024ce;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t323;
    *(uint8_t*)0x7fff001fee7e = t324;
    *(uint8_t*)0x7fff001fee7d = t325;
    *(uint8_t*)0x7fff001fee7c = t326;
    *(uint8_t*)0x7fff001fee7b = t327;
    *(uint8_t*)0x7fff001fee7a = t328;
    *(uint8_t*)0x7fff001fee79 = t329;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t337;
    *(uint8_t*)0x7fff001feebe = t338;
    *(uint8_t*)0x7fff001feebd = t339;
    *(uint8_t*)0x7fff001feebc = t340;
    *(uint8_t*)0x7fff001feebb = t341;
    *(uint8_t*)0x7fff001feeba = t342;
    *(uint8_t*)0x7fff001feeb9 = t343;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t344;
    *(uint8_t*)0x7fff001feec6 = t345;
    *(uint8_t*)0x7fff001feec5 = t346;
    *(uint8_t*)0x7fff001feec4 = t347;
    *(uint8_t*)0x7fff001feec3 = t348;
    *(uint8_t*)0x7fff001feec2 = t349;
    *(uint8_t*)0x7fff001feec1 = t350;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t351;
    *(uint8_t*)0x7fff001feee6 = t352;
    *(uint8_t*)0x7fff001feee5 = t353;
    *(uint8_t*)0x7fff001feee4 = t354;
    *(uint8_t*)0x7fff001feee3 = t355;
    *(uint8_t*)0x7fff001feee2 = t356;
    *(uint8_t*)0x7fff001feee1 = t357;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t358;
    *(uint8_t*)0x7fff001feefe = t359;
    *(uint8_t*)0x7fff001feefd = t360;
    *(uint8_t*)0x7fff001feefc = t361;
    *(uint8_t*)0x7fff001feefb = t362;
    *(uint8_t*)0x7fff001feefa = t363;
    *(uint8_t*)0x7fff001feef9 = t364;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t365;
    *(uint8_t*)0x7fff001fef0e = t366;
    *(uint8_t*)0x7fff001fef0d = t367;
    *(uint8_t*)0x7fff001fef0c = t368;
    *(uint8_t*)0x7fff001fef0b = t369;
    *(uint8_t*)0x7fff001fef0a = t370;
    *(uint8_t*)0x7fff001fef09 = t371;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t372;
    *(uint8_t*)0x7fff001fef36 = t373;
    *(uint8_t*)0x7fff001fef35 = t374;
    *(uint8_t*)0x7fff001fef34 = t375;
    *(uint8_t*)0x7fff001fef33 = t376;
    *(uint8_t*)0x7fff001fef32 = t377;
    *(uint8_t*)0x7fff001fef31 = t378;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t386;
    *(uint8_t*)0x7fff001fef7e = t387;
    *(uint8_t*)0x7fff001fef7d = t388;
    *(uint8_t*)0x7fff001fef7c = t389;
    *(uint8_t*)0x7fff001fef7b = t390;
    *(uint8_t*)0x7fff001fef7a = t391;
    *(uint8_t*)0x7fff001fef79 = t392;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t393;
    *(uint8_t*)0x7fff001fefbe = t394;
    *(uint8_t*)0x7fff001fefbd = t395;
    *(uint8_t*)0x7fff001fefbc = t396;
    *(uint8_t*)0x7fff001fefbb = t397;
    *(uint8_t*)0x7fff001fefba = t398;
    *(uint8_t*)0x7fff001fefb9 = t399;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1804024d8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808f8e94: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808f8ea5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ec1eb0: push rbp
    *(uint8_t*)0x7fff001fee37 = t393;
    *(uint8_t*)0x7fff001fee36 = t394;
    *(uint8_t*)0x7fff001fee35 = t395;
    *(uint8_t*)0x7fff001fee34 = t396;
    *(uint8_t*)0x7fff001fee33 = t397;
    *(uint8_t*)0x7fff001fee32 = t398;
    *(uint8_t*)0x7fff001fee31 = t399;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ec1ec6: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x180ec1edd: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v2809;

    // 0x180ec1eee: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf2e6b1df52a60071;

    // 0x180ec1f04: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf2e6b1df52a60072;

    // 0x180ec1f0d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2853;

    // 0x180ec1f24: lea edx, [rax + rdi]
    *(bytes<0>*)<sym> = t400;

    // 0x180ec1f31: mov esi, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x180ec1f33: and esi, ebx
    *(bytes<0>*)<sym> = t402;

    // 0x180ec1f35: and edx, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x180ec1f3a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t404;
    *(uint8_t*)0x7fff001fee16 = t405;
    *(uint8_t*)0x7fff001fee15 = t406;
    *(uint8_t*)0x7fff001fee14 = t407;
    *(uint8_t*)0x7fff001fee13 = t408;
    *(uint8_t*)0x7fff001fee12 = t409;
    *(uint8_t*)0x7fff001fee11 = t410;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x180ec1f42: mov ecx, edi
    *(bytes<0>*)<sym> = t411;

    // 0x180ec1f44: and ecx, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x180ec1f53: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v2951;

    // 0x180ec1f67: cmp esi, edx
    *(bytes<0>*)<sym> = t413;

    // 0x180ec1f6c: lea esi, [rax + r8]
    *(bytes<0>*)<sym> = t414;

    // 0x180ec1f70: add edi, esi
    *(bytes<0>*)<sym> = t415;

    // 0x180ec1f7b: and ebx, r14d
    *(bytes<0>*)<sym> = t416;

    // 0x180ec1f8c: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3051;

    // 0x180ec1f96: cmp ecx, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x180ec1f9b: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t418;

    // 0x180ec1fab: movzx eax, al
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x180ec2035: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3266;

    // 0x180ec204b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3301;

    // 0x180ec2057: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v3138;

    // 0x180ec208a: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v3205;

    // 0x180ec20a0: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3412;

    // 0x180ec20a9: mov dword ptr [rbp - 0x16c], ebx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x180ec20eb: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3506;

    // 0x180ec20fa: mov dword ptr [rbp - 0x168], eax
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x180ec2106: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2792;

    // 0x180ec2111: mov edi, r8d
    *(bytes<0>*)<sym> = t421;

    // 0x180ec2119: and edi, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x180ec211b: lea eax, [r8 + 0x48]
    *(bytes<0>*)<sym> = t423;

    // 0x180ec211f: and eax, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x180ec2128: mov esi, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x180ec212a: and esi, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x180ec2135: cmp eax, 0x48
    *(bytes<0>*)<sym> = t427;

    // 0x180ec213c: lea r11d, [r9 + rcx]
    *(bytes<0>*)<sym> = t428;

    // 0x180ec2151: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t429;

    // 0x180ec2161: movzx r9d, r9b
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x180ec2185: lea r12d, [r8 + 0x20]
    *(bytes<0>*)<sym> = t432;

    // 0x180ec2189: and r12d, r13d
    *(bytes<0>*)<sym> = t433;

    // 0x180ec218f: cmp r12d, 0x20
    *(bytes<0>*)<sym> = t434;

    // 0x180ec2197: lea r11d, [r9 + rcx]
    *(bytes<0>*)<sym> = t435;

    // 0x180ec21a5: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t436;

    // 0x180ec21b5: movzx r9d, r9b
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x180ec21cd: lea r9d, [r8 + 0x30]
    *(bytes<0>*)<sym> = t439;

    // 0x180ec21d8: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3537;

    // 0x180ec21eb: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v3863;

    // 0x180ec21f8: and r9d, r14d
    *(bytes<0>*)<sym> = t440;

    // 0x180ec21fb: cmp r9d, edi
    *(bytes<0>*)<sym> = t441;

    // 0x180ec21fe: adc ecx, 0
    *(bytes<0>*)<sym> = t442;

    // 0x180ec220a: and edi, r14d
    *(bytes<0>*)<sym> = t443;

    // 0x180ec220d: cmp edi, esi
    *(bytes<0>*)<sym> = t444;

    // 0x180ec2213: movzx ecx, r10b
    *(bytes<0>*)<sym> = t445;
    *(bytes<0>*)<sym> = t446;

    // 0x180ec222e: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x84;
    *(uint8_t*)0x7fff001fecae = 0x43;
    *(uint8_t*)0x7fff001fecad = 0xd4;
    *(uint8_t*)0x7fff001fecac = 0xef;
    *(uint8_t*)0x7fff001fecab = 0x45;
    *(uint8_t*)0x7fff001fecaa = 0xb2;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v3981;

    // 0x180ec2239: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t447;
    *(uint8_t*)0x7fff001fed0e = t448;
    *(uint8_t*)0x7fff001fed0d = t449;
    *(uint8_t*)0x7fff001fed0c = t450;
    *(uint8_t*)0x7fff001fed0b = t451;
    *(uint8_t*)0x7fff001fed0a = t452;
    *(uint8_t*)0x7fff001fed09 = t453;
    *(uint64_t*)0x7fff001fed08 = v3994;

    // 0x180ec2244: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v4007;

    // 0x180ec224f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t454;
    *(uint8_t*)0x7fff001fed4e = t455;
    *(uint8_t*)0x7fff001fed4d = t456;
    *(uint8_t*)0x7fff001fed4c = t457;
    *(uint8_t*)0x7fff001fed4b = t458;
    *(uint8_t*)0x7fff001fed4a = t459;
    *(uint8_t*)0x7fff001fed49 = t460;
    *(uint64_t*)0x7fff001fed48 = v4020;

    // 0x180ec225d: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t461;
    *(uint8_t*)0x7fff001fec56 = t462;
    *(uint8_t*)0x7fff001fec55 = t463;
    *(uint8_t*)0x7fff001fec54 = t464;
    *(uint8_t*)0x7fff001fec53 = t465;
    *(uint8_t*)0x7fff001fec52 = t466;
    *(uint8_t*)0x7fff001fec51 = t467;
    *(uint64_t*)0x7fff001fec50 = v4033;

    // 0x180ec226b: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t468;
    *(uint8_t*)0x7fff001fec4e = t469;
    *(uint8_t*)0x7fff001fec4d = t470;
    *(uint8_t*)0x7fff001fec4c = t471;
    *(uint8_t*)0x7fff001fec4b = t472;
    *(uint8_t*)0x7fff001fec4a = t473;
    *(uint8_t*)0x7fff001fec49 = t474;
    *(uint64_t*)0x7fff001fec48 = v4046;

    // 0x180ec2279: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t475;
    *(uint8_t*)0x7fff001fed66 = t476;
    *(uint8_t*)0x7fff001fed65 = t477;
    *(uint8_t*)0x7fff001fed64 = t478;
    *(uint8_t*)0x7fff001fed63 = t479;
    *(uint8_t*)0x7fff001fed62 = t480;
    *(uint8_t*)0x7fff001fed61 = t481;
    *(uint64_t*)0x7fff001fed60 = v4059;

    // 0x180ec2287: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4072;

    // 0x180ec229c: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x60;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x4;
    *(uint64_t*)0x7fff001fec38 = v4087;

    // 0x180ec22aa: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t482;
    *(uint8_t*)0x7fff001fec46 = t483;
    *(uint8_t*)0x7fff001fec45 = t484;
    *(uint8_t*)0x7fff001fec44 = t485;
    *(uint8_t*)0x7fff001fec43 = t486;
    *(uint8_t*)0x7fff001fec42 = t487;
    *(uint8_t*)0x7fff001fec41 = t488;
    *(uint64_t*)0x7fff001fec40 = v4100;

    // 0x180ec22b8: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t489;
    *(uint8_t*)0x7fff001fece6 = t490;
    *(uint8_t*)0x7fff001fece5 = t491;
    *(uint8_t*)0x7fff001fece4 = t492;
    *(uint8_t*)0x7fff001fece3 = t493;
    *(uint8_t*)0x7fff001fece2 = t494;
    *(uint8_t*)0x7fff001fece1 = t495;
    *(uint64_t*)0x7fff001fece0 = v4113;

    // 0x180ec22c6: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4126;

    // 0x180ec22d4: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v4139;

    // 0x180ec22ff: lea r11d, [rcx + r14]
    *(bytes<0>*)<sym> = t496;

    // 0x180ec2306: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t497;
    *(uint8_t*)0x7fff001fedb6 = t498;
    *(uint8_t*)0x7fff001fedb5 = t499;
    *(uint8_t*)0x7fff001fedb4 = t500;
    *(uint8_t*)0x7fff001fedb3 = t501;
    *(uint8_t*)0x7fff001fedb2 = t502;
    *(uint8_t*)0x7fff001fedb1 = t503;
    *(uint64_t*)0x7fff001fedb0 = v4160;

    // 0x180ec231f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4221;

    // 0x180ec233e: and esi, eax
    *(bytes<0>*)<sym> = t504;

    // 0x180ec2340: and r11d, eax
    *(bytes<0>*)<sym> = t504;

    // 0x180ec234c: cmp ecx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x180ec2351: add edi, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x180ec2355: and ecx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x180ec2357: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = t508;
    *(uint8_t*)0x7fff001fedc6 = t509;
    *(uint8_t*)0x7fff001fedc5 = t510;
    *(uint8_t*)0x7fff001fedc4 = t511;
    *(uint32_t*)0x7fff001fedc4 = v4320;

    // 0x180ec235a: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec237a: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t512;
    *(uint8_t*)0x7fff001fed06 = t513;
    *(uint8_t*)0x7fff001fed05 = t514;
    *(uint8_t*)0x7fff001fed04 = t515;
    *(uint8_t*)0x7fff001fed03 = t516;
    *(uint8_t*)0x7fff001fed02 = t517;
    *(uint8_t*)0x7fff001fed01 = t518;
    *(uint64_t*)0x7fff001fed00 = v4265;

    // 0x180ec2388: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t519;
    *(uint8_t*)0x7fff001fed8e = t520;
    *(uint8_t*)0x7fff001fed8d = t521;
    *(uint8_t*)0x7fff001fed8c = t522;
    *(uint8_t*)0x7fff001fed8b = t523;
    *(uint8_t*)0x7fff001fed8a = t524;
    *(uint8_t*)0x7fff001fed89 = t525;
    *(uint64_t*)0x7fff001fed88 = v4393;

    // 0x180ec2395: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t526;
    *(uint8_t*)0x7fff001fed26 = t527;
    *(uint8_t*)0x7fff001fed25 = t528;
    *(uint8_t*)0x7fff001fed24 = t529;
    *(uint8_t*)0x7fff001fed23 = t530;
    *(uint8_t*)0x7fff001fed22 = t531;
    *(uint8_t*)0x7fff001fed21 = t532;
    *(uint64_t*)0x7fff001fed20 = v4085;

    // 0x180ec23aa: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t533;
    *(uint8_t*)0x7fff001fed16 = t534;
    *(uint8_t*)0x7fff001fed15 = t535;
    *(uint8_t*)0x7fff001fed14 = t536;
    *(uint8_t*)0x7fff001fed13 = t537;
    *(uint8_t*)0x7fff001fed12 = t538;
    *(uint8_t*)0x7fff001fed11 = t539;
    *(uint64_t*)0x7fff001fed10 = v4441;

    // 0x180ec23c9: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t540;
    *(uint8_t*)0x7fff001fee26 = t541;
    *(uint8_t*)0x7fff001fee25 = t542;
    *(uint8_t*)0x7fff001fee24 = t543;
    *(uint8_t*)0x7fff001fee23 = t544;
    *(uint8_t*)0x7fff001fee22 = t545;
    *(uint8_t*)0x7fff001fee21 = t546;
    *(uint64_t*)0x7fff001fee20 = v4489;

    // 0x180ec23e1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t547;
    *(uint8_t*)0x7fff001fecee = t548;
    *(uint8_t*)0x7fff001feced = t549;
    *(uint8_t*)0x7fff001fecec = t550;
    *(uint8_t*)0x7fff001feceb = t551;
    *(uint8_t*)0x7fff001fecea = t552;
    *(uint8_t*)0x7fff001fece9 = t553;
    *(uint64_t*)0x7fff001fece8 = v4521;

    // 0x180ec23eb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t554;
    *(uint8_t*)0x7fff001fed46 = t555;
    *(uint8_t*)0x7fff001fed45 = t556;
    *(uint8_t*)0x7fff001fed44 = t557;
    *(uint8_t*)0x7fff001fed43 = t558;
    *(uint8_t*)0x7fff001fed42 = t559;
    *(uint8_t*)0x7fff001fed41 = t560;
    *(uint64_t*)0x7fff001fed40 = v4539;

    // 0x180ec23f2: lea r9d, [rsi + r14]
    *(bytes<0>*)<sym> = t561;

    // 0x180ec23f6: or esi, r14d
    *(bytes<0>*)<sym> = t561;

    // 0x180ec23fc: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4207;

    // 0x180ec240e: and edx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x180ec2410: and edi, eax
    *(bytes<0>*)<sym> = t562;

    // 0x180ec242c: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180ec2434: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180ec243e: mov dword ptr [rbp - 0xbc], r14d
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x180ec244d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4686;

    // 0x180ec245e: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4720;

    // 0x180ec2469: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4738;

    // 0x180ec247e: cmp dword ptr [rbp - 4], edi
    *(bytes<0>*)<sym> = t563;

    // 0x180ec2484: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4789;

    // 0x180ec248a: cmp esi, edi
    *(bytes<0>*)<sym> = t563;

    // 0x180ec248f: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2c = t564;
    *(uint32_t*)0x7fff001fee2c = t565;

    // 0x180ec24af: shr eax, 0x15
    *(bytes<0>*)<sym> = t566;

    // 0x180ec24c4: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t567;
    *(uint8_t*)0x7fff001fed1e = t568;
    *(uint8_t*)0x7fff001fed1d = t569;
    *(uint8_t*)0x7fff001fed1c = t570;
    *(uint8_t*)0x7fff001fed1b = t571;
    *(uint8_t*)0x7fff001fed1a = t572;
    *(uint8_t*)0x7fff001fed19 = t573;
    *(uint64_t*)0x7fff001fed18 = v4872;

    // 0x180ec24da: shr qword ptr [rbp - 0x10], 0x15
    *(uint8_t*)0x7fff001fee27 = t574;
    *(uint8_t*)0x7fff001fee26 = t575;
    *(uint8_t*)0x7fff001fee25 = t576;
    *(uint8_t*)0x7fff001fee24 = t577;
    *(uint8_t*)0x7fff001fee23 = t578;
    *(uint8_t*)0x7fff001fee22 = t579;
    *(uint8_t*)0x7fff001fee21 = t580;
    *(uint64_t*)0x7fff001fee20 = t581;

    // 0x180ec24e3: shr esi, 0xd
    *(bytes<0>*)<sym> = t582;

    // 0x180ec24f1: test edx, edx
    *(bytes<0>*)<sym> = v4320;

    // 0x180ec24fc: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2501: movzx edx, bl
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x180ec2504: shl edx, 0x10
    *(bytes<0>*)<sym> = t585;

    // 0x180ec2507: or edx, esi
    *(bytes<0>*)<sym> = t586;

    // 0x180ec2509: and edx, 0x3fffff
    *(bytes<0>*)<sym> = t587;

    // 0x180ec2523: shr edx, 0x15
    *(bytes<0>*)<sym> = t588;

    // 0x180ec2548: cmp rdx, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t589;

    // 0x180ec2553: cmp r13, rdx
    *(bytes<0>*)<sym> = t590;

    // 0x180ec255c: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t591;
    *(uint8_t*)0x7fff001fed8e = t592;
    *(uint8_t*)0x7fff001fed8d = t593;
    *(uint8_t*)0x7fff001fed8c = t594;
    *(uint8_t*)0x7fff001fed8b = t595;
    *(uint8_t*)0x7fff001fed8a = t596;
    *(uint8_t*)0x7fff001fed89 = t597;
    *(uint64_t*)0x7fff001fed88 = v5120;

    // 0x180ec2563: mov eax, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x180ec2566: shl eax, 0xd
    *(bytes<0>*)<sym> = t599;

    // 0x180ec2570: or r11d, eax
    *(bytes<0>*)<sym> = t600;

    // 0x180ec257b: lea r10d, [rcx + rax]
    *(bytes<0>*)<sym> = t601;

    // 0x180ec2582: add eax, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t602;

    // 0x180ec2585: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t603;
    *(uint8_t*)0x7fff001fee1e = t604;
    *(uint8_t*)0x7fff001fee1d = t605;
    *(uint8_t*)0x7fff001fee1c = t606;
    *(uint8_t*)0x7fff001fee1b = t607;
    *(uint8_t*)0x7fff001fee1a = t608;
    *(uint8_t*)0x7fff001fee19 = t609;
    *(uint64_t*)0x7fff001fee18 = v5175;

    // 0x180ec258c: sub r8d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x180ec258f: add r8d, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x180ec2599: lea r14d, [rax + r8*2]
    *(bytes<0>*)<sym> = t612;

    // 0x180ec25a2: and r14d, edx
    *(bytes<0>*)<sym> = t613;

    // 0x180ec25a5: mov dword ptr [rbp - 0x148], r14d
    *(uint8_t*)0x7fff001feceb = t614;
    *(uint8_t*)0x7fff001fecea = t615;
    *(uint8_t*)0x7fff001fece9 = t616;
    *(uint32_t*)0x7fff001fece8 = v5221;

    // 0x180ec25ac: shl r14d, 4
    *(bytes<0>*)<sym> = t617;

    // 0x180ec25b3: shr ecx, 0xd
    *(bytes<0>*)<sym> = t618;

    // 0x180ec25b8: shl ecx, 0x12
    *(bytes<0>*)<sym> = t619;

    // 0x180ec25bb: or ecx, r14d
    *(bytes<0>*)<sym> = t620;

    // 0x180ec25cc: and r15d, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x180ec25dd: and r12d, eax
    *(bytes<0>*)<sym> = t622;

    // 0x180ec25e0: and esi, edx
    *(bytes<0>*)<sym> = t623;

    // 0x180ec25e2: mov dword ptr [rbp - 0x6c], esi
    *(uint8_t*)0x7fff001fedc7 = t624;
    *(uint8_t*)0x7fff001fedc6 = t625;
    *(uint8_t*)0x7fff001fedc5 = t626;
    *(uint8_t*)0x7fff001fedc4 = t627;
    *(uint32_t*)0x7fff001fedc4 = v5314;

    // 0x180ec25e5: cmp edi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec25eb: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5295;

    // 0x180ec2601: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5352;

    // 0x180ec2616: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t628;
    *(uint8_t*)0x7fff001fecf6 = t629;
    *(uint8_t*)0x7fff001fecf5 = t630;
    *(uint8_t*)0x7fff001fecf4 = t631;
    *(uint8_t*)0x7fff001fecf3 = t632;
    *(uint8_t*)0x7fff001fecf2 = t633;
    *(uint8_t*)0x7fff001fecf1 = t634;
    *(uint64_t*)0x7fff001fecf0 = v5371;

    // 0x180ec2624: and ebx, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x180ec2628: shl ecx, 0x1c
    *(bytes<0>*)<sym> = t636;

    // 0x180ec2636: add esi, 8
    *(bytes<0>*)<sym> = t637;

    // 0x180ec263c: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5419;

    // 0x180ec2645: and edx, 0x1ffffff0
    *(bytes<0>*)<sym> = t638;

    // 0x180ec2650: and r13d, eax
    *(bytes<0>*)<sym> = t639;

    // 0x180ec2653: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t640;
    *(uint8_t*)0x7fff001fee26 = t641;
    *(uint8_t*)0x7fff001fee25 = t642;
    *(uint8_t*)0x7fff001fee24 = t643;
    *(uint8_t*)0x7fff001fee23 = t644;
    *(uint8_t*)0x7fff001fee22 = t645;
    *(uint8_t*)0x7fff001fee21 = t646;
    *(uint64_t*)0x7fff001fee20 = v5466;

    // 0x180ec2657: and esi, eax
    *(bytes<0>*)<sym> = t647;

    // 0x180ec265f: cmp edx, r13d
    *(bytes<0>*)<sym> = t648;

    // 0x180ec2665: cmp esi, r13d
    *(bytes<0>*)<sym> = t649;

    // 0x180ec2668: lea edx, [rcx + rdi]
    *(bytes<0>*)<sym> = t650;

    // 0x180ec266b: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = v5524;

    // 0x180ec266e: adc edi, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x180ec2672: shr edx, 1
    *(bytes<0>*)<sym> = t652;

    // 0x180ec2674: shr r8d, 0x17
    *(bytes<0>*)<sym> = t653;

    // 0x180ec2678: and r8d, 0xf
    *(bytes<0>*)<sym> = t654;

    // 0x180ec267f: cmp r15d, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x180ec2686: cmp r15d, r14d
    *(bytes<0>*)<sym> = t656;

    // 0x180ec2689: adc r13d, r8d
    *(bytes<0>*)<sym> = t657;

    // 0x180ec268f: shr r8d, 0x1b
    *(bytes<0>*)<sym> = t658;

    // 0x180ec26a5: mov r14d, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x180ec26a8: shr r14d, 0x10
    *(bytes<0>*)<sym> = t660;

    // 0x180ec26b2: add r10d, r11d
    *(bytes<0>*)<sym> = t661;

    // 0x180ec26b5: and r10d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x180ec26b8: cmp dword ptr [rbp - 0x30], r10d
    *(bytes<0>*)<sym> = t663;

    // 0x180ec26c4: add r11d, eax
    *(bytes<0>*)<sym> = t664;

    // 0x180ec26c7: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t665;

    // 0x180ec26db: cmp r12d, r10d
    *(bytes<0>*)<sym> = t666;

    // 0x180ec26e1: test dword ptr [rbp - 0x18], 0x1fffffff
    *(bytes<0>*)<sym> = t667;

    // 0x180ec26f2: mov r9d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t565;

    // 0x180ec2709: movzx eax, r8b
    *(bytes<0>*)<sym> = t668;
    *(bytes<0>*)<sym> = t669;

    // 0x180ec270d: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = t670;
    *(uint8_t*)0x7fff001fee2e = t671;
    *(uint8_t*)0x7fff001fee2d = t672;
    *(uint8_t*)0x7fff001fee2c = v5789;
    *(uint32_t*)0x7fff001fee2c = v5790;

    // 0x180ec2713: shl r8d, 4
    *(bytes<0>*)<sym> = t673;

    // 0x180ec2717: add r8d, r13d
    *(bytes<0>*)<sym> = t674;

    // 0x180ec2720: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t675;
    *(uint8_t*)0x7fff001fed06 = t676;
    *(uint8_t*)0x7fff001fed05 = t677;
    *(uint8_t*)0x7fff001fed04 = t678;
    *(uint8_t*)0x7fff001fed03 = t679;
    *(uint8_t*)0x7fff001fed02 = t680;
    *(uint8_t*)0x7fff001fed01 = t681;
    *(uint64_t*)0x7fff001fed00 = v5811;

    // 0x180ec2727: shl r14d, 0x1b
    *(bytes<0>*)<sym> = t682;

    // 0x180ec272b: or r14d, edx
    *(bytes<0>*)<sym> = t683;

    // 0x180ec272e: add edi, r14d
    *(bytes<0>*)<sym> = t684;

    // 0x180ec2748: shr edi, 2
    *(bytes<0>*)<sym> = t685;

    // 0x180ec2756: and ebx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x180ec2758: and edx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x180ec275e: add r14d, r12d
    *(bytes<0>*)<sym> = t688;

    // 0x180ec2764: and r8d, eax
    *(bytes<0>*)<sym> = t689;

    // 0x180ec276d: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t690;

    // 0x180ec277b: cmp ebx, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x180ec2785: cmp edx, r8d
    *(bytes<0>*)<sym> = t692;

    // 0x180ec2788: lea eax, [r9 + rdi]
    *(bytes<0>*)<sym> = t693;

    // 0x180ec278c: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t694;
    *(uint8_t*)0x7fff001fedea = t695;
    *(uint8_t*)0x7fff001fede9 = t696;
    *(uint32_t*)0x7fff001fede8 = v5986;

    // 0x180ec2792: movzx ecx, r9b
    *(bytes<0>*)<sym> = t697;
    *(bytes<0>*)<sym> = t698;

    // 0x180ec27ed: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x38;

    // 0x180ec2803: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2842: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t699;
    *(uint8_t*)0x7fff001fee16 = t700;
    *(uint8_t*)0x7fff001fee15 = t701;
    *(uint8_t*)0x7fff001fee14 = t702;
    *(uint8_t*)0x7fff001fee13 = t703;
    *(uint8_t*)0x7fff001fee12 = t704;
    *(uint8_t*)0x7fff001fee11 = t705;
    *(uint64_t*)0x7fff001fee10 = v6237;

    // 0x180ec2853: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6272;

    // 0x180ec2883: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec288b: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec28b4: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6323;

    // 0x180ec28ca: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec28d8: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec28e0: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec298a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6575;

    // 0x180ec29b3: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v6693;

    // 0x180ec2a03: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2a10: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6879;

    // 0x180ec2a22: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6897;

    // 0x180ec2a3f: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2a53: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2a94: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7068;

    // 0x180ec2aab: lea r8d, [rdi + 0x38]
    *(bytes<0>*)<sym> = t706;

    // 0x180ec2ab4: and r8d, eax
    *(bytes<0>*)<sym> = t707;

    // 0x180ec2ac3: cmp r8d, 0x38
    *(bytes<0>*)<sym> = t708;

    // 0x180ec2acb: add edx, edi
    *(bytes<0>*)<sym> = t709;

    // 0x180ec2ae1: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t710;

    // 0x180ec2aeb: and r10d, edi
    *(bytes<0>*)<sym> = t711;

    // 0x180ec2aee: add r10d, r9d
    *(bytes<0>*)<sym> = t712;

    // 0x180ec2b10: movzx eax, byte ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t713;

    // 0x180ec2b1e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t714;
    *(uint8_t*)0x7fff001fee26 = t715;
    *(uint8_t*)0x7fff001fee25 = t716;
    *(uint8_t*)0x7fff001fee24 = t717;
    *(uint8_t*)0x7fff001fee23 = t718;
    *(uint8_t*)0x7fff001fee22 = t719;
    *(uint8_t*)0x7fff001fee21 = t720;
    *(uint64_t*)0x7fff001fee20 = v7255;

    // 0x180ec2b43: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v7081;

    // 0x180ec2b63: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2b70: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2b9a: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2ba1: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2bb1: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2c44: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2c4d: mov dword ptr [rbp - 0x110], edi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x180ec2c53: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180ec2c92: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2c9c: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7786;

    // 0x180ec2ca3: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180ec2ce7: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2ced: mov dword ptr [rbp - 0x164], ebx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint32_t*)0x7fff001feccc = 0x1;

    // 0x180ec2cf3: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180ec2d07: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7914;

    // 0x180ec2e02: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x28;
    *(uint8_t*)0x7fff001fed16 = 0xb2;
    *(uint8_t*)0x7fff001fed15 = 0x6a;
    *(uint8_t*)0x7fff001fed14 = 0x2b;
    *(uint8_t*)0x7fff001fed13 = 0x49;
    *(uint8_t*)0x7fff001fed12 = 0xa1;
    *(uint8_t*)0x7fff001fed11 = 0x50;
    *(uint64_t*)0x7fff001fed10 = v8201;

    // 0x180ec2e1c: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0xaf;
    *(uint8_t*)0x7fff001fec86 = 0xff;
    *(uint8_t*)0x7fff001fec85 = 0x2d;
    *(uint8_t*)0x7fff001fec84 = 0xd1;
    *(uint8_t*)0x7fff001fec83 = 0xbf;
    *(uint8_t*)0x7fff001fec82 = 0x7f;
    *(uint8_t*)0x7fff001fec81 = 0x7f;
    *(uint64_t*)0x7fff001fec80 = v8236;

    // 0x180ec2e63: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0xad;
    *(uint8_t*)0x7fff001fec8e = 0x20;
    *(uint8_t*)0x7fff001fec8d = 0x12;
    *(uint8_t*)0x7fff001fec8c = 0x8c;
    *(uint8_t*)0x7fff001fec8b = 0x12;
    *(uint8_t*)0x7fff001fec8a = 0xdd;
    *(uint8_t*)0x7fff001fec89 = 0x9c;
    *(uint64_t*)0x7fff001fec88 = v8316;

    // 0x180ec2e75: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v8338;

    // 0x180ec2e80: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7959;

    // 0x180ec2ea8: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8409;

    // 0x180ec2eb2: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v8422;

    // 0x180ec2eb6: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ec2ebd: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8448;

    // 0x180ec2ec7: mov dword ptr [rbp - 0x154], esi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x180ec2ecd: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec2ed2: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8491;

    // 0x180ec2ee1: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x180ec2eea: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8526;

    // 0x180ec2f74: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8666;

    // 0x180ec2f85: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = 0x14;
    *(uint8_t*)0x7fff001fec66 = 0x8b;
    *(uint8_t*)0x7fff001fec65 = 0x2d;
    *(uint8_t*)0x7fff001fec64 = 0xe1;
    *(uint8_t*)0x7fff001fec63 = 0xb7;
    *(uint8_t*)0x7fff001fec62 = 0x9;
    *(uint8_t*)0x7fff001fec61 = 0xa0;
    *(uint64_t*)0x7fff001fec60 = v8703;

    // 0x180ec2fc3: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0xef;
    *(uint8_t*)0x7fff001fec76 = 0x34;
    *(uint8_t*)0x7fff001fec75 = 0xcb;
    *(uint8_t*)0x7fff001fec74 = 0xbb;
    *(uint8_t*)0x7fff001fec73 = 0x8a;
    *(uint8_t*)0x7fff001fec72 = 0xe2;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8764;

    // 0x180ec3000: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8846;

    // 0x180ec301e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8880;

    // 0x180ec303f: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8930;

    // 0x180ec306a: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xc7;
    *(uint8_t*)0x7fff001fec9e = 0xde;
    *(uint8_t*)0x7fff001fec9d = 0x59;
    *(uint8_t*)0x7fff001fec9c = 0x64;
    *(uint8_t*)0x7fff001fec9b = 0xba;
    *(uint8_t*)0x7fff001fec9a = 0x35;
    *(uint8_t*)0x7fff001fec99 = 0xd2;
    *(uint64_t*)0x7fff001fec98 = v8987;

    // 0x180ec30ba: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x180ec3106: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xe0;
    *(uint8_t*)0x7fff001feca6 = 0x48;
    *(uint8_t*)0x7fff001feca5 = 0xdd;
    *(uint8_t*)0x7fff001feca4 = 0x41;
    *(uint8_t*)0x7fff001feca3 = 0x6e;
    *(uint8_t*)0x7fff001feca2 = 0xa2;
    *(uint8_t*)0x7fff001feca1 = 0x7d;
    *(uint64_t*)0x7fff001feca0 = v9177;

    // 0x180ec3111: mov dword ptr [rbp - 0x15c], r15d
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x180ec3147: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x52;
    *(uint8_t*)0x7fff001fec7e = 0xa;
    *(uint8_t*)0x7fff001fec7d = 0xf8;
    *(uint8_t*)0x7fff001fec7c = 0x54;
    *(uint8_t*)0x7fff001fec7b = 0x24;
    *(uint8_t*)0x7fff001fec7a = 0x8;
    *(uint8_t*)0x7fff001fec79 = 0xf9;
    *(uint64_t*)0x7fff001fec78 = v9255;

    // 0x180ec31b5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9391;

    // 0x180ec31f4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9485;

    // 0x180ec3208: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x14;
    *(uint8_t*)0x7fff001fed5e = 0x3;
    *(uint8_t*)0x7fff001fed5d = 0xfe;
    *(uint8_t*)0x7fff001fed5c = 0xb8;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0x51;
    *(uint8_t*)0x7fff001fed59 = 0x14;
    *(uint64_t*)0x7fff001fed58 = v9519;

    // 0x180ec3256: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x180ec3268: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t721;
    *(uint8_t*)0x7fff001fecfe = t722;
    *(uint8_t*)0x7fff001fecfd = t723;
    *(uint8_t*)0x7fff001fecfc = t724;
    *(uint8_t*)0x7fff001fecfb = t725;
    *(uint8_t*)0x7fff001fecfa = t726;
    *(uint8_t*)0x7fff001fecf9 = t727;
    *(uint64_t*)0x7fff001fecf8 = v9643;

    // 0x180ec3279: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9671;

    // 0x180ec3288: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v9691;

    // 0x180ec32af: lea ecx, [r12 + rdx]
    *(bytes<0>*)<sym> = t728;

    // 0x180ec32d6: and r10d, esi
    *(bytes<0>*)<sym> = t729;

    // 0x180ec32d9: and ecx, esi
    *(bytes<0>*)<sym> = t729;

    // 0x180ec32ef: add eax, r11d
    *(bytes<0>*)<sym> = t730;

    // 0x180ec32f4: cmp ebx, r10d
    *(bytes<0>*)<sym> = t731;

    // 0x180ec32fd: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec3303: add eax, esi
    *(bytes<0>*)<sym> = t732;

    // 0x180ec332c: and r15d, eax
    *(bytes<0>*)<sym> = t733;

    // 0x180ec332f: and r13d, eax
    *(bytes<0>*)<sym> = t733;

    // 0x180ec333d: cmp r14d, r15d
    *(bytes<0>*)<sym> = t734;

    // 0x180ec3344: add r11d, esi
    *(bytes<0>*)<sym> = t735;

    // 0x180ec3347: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t736;

    // 0x180ec3358: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec3365: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec33a7: movzx edx, r10b
    *(bytes<0>*)<sym> = t737;
    *(bytes<0>*)<sym> = t738;

    // 0x180ec33bd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t739;
    *(uint8_t*)0x7fff001fed4e = t740;
    *(uint8_t*)0x7fff001fed4d = t741;
    *(uint8_t*)0x7fff001fed4c = t742;
    *(uint8_t*)0x7fff001fed4b = t743;
    *(uint8_t*)0x7fff001fed4a = t744;
    *(uint8_t*)0x7fff001fed49 = t745;
    *(uint64_t*)0x7fff001fed48 = v10164;

    // 0x180ec341c: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180ec3444: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180ec344f: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10410;

    // 0x180ec3464: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec349e: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec34b6: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec34bf: cmp dword ptr [rbp - 0xb0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec34d9: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec34e2: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec35ff: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t746;
    *(uint8_t*)0x7fff001fed9e = t747;
    *(uint8_t*)0x7fff001fed9d = t748;
    *(uint8_t*)0x7fff001fed9c = t749;
    *(uint8_t*)0x7fff001fed9b = t750;
    *(uint8_t*)0x7fff001fed9a = t751;
    *(uint8_t*)0x7fff001fed99 = t752;
    *(uint64_t*)0x7fff001fed98 = v11020;

    // 0x180ec361e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t753;
    *(uint8_t*)0x7fff001fed96 = t754;
    *(uint8_t*)0x7fff001fed95 = t755;
    *(uint8_t*)0x7fff001fed94 = t756;
    *(uint8_t*)0x7fff001fed93 = t757;
    *(uint8_t*)0x7fff001fed92 = t758;
    *(uint8_t*)0x7fff001fed91 = t759;
    *(uint64_t*)0x7fff001fed90 = v11055;

    // 0x180ec3644: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t760;
    *(uint8_t*)0x7fff001fedfe = t761;
    *(uint8_t*)0x7fff001fedfd = t762;
    *(uint8_t*)0x7fff001fedfc = t763;
    *(uint8_t*)0x7fff001fedfb = t764;
    *(uint8_t*)0x7fff001fedfa = t765;
    *(uint8_t*)0x7fff001fedf9 = t766;
    *(uint64_t*)0x7fff001fedf8 = v11099;

    // 0x180ec3675: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v11163;

    // 0x180ec371f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t767;
    *(uint8_t*)0x7fff001fed8e = t768;
    *(uint8_t*)0x7fff001fed8d = t769;
    *(uint8_t*)0x7fff001fed8c = t770;
    *(uint8_t*)0x7fff001fed8b = t771;
    *(uint8_t*)0x7fff001fed8a = t772;
    *(uint8_t*)0x7fff001fed89 = t773;
    *(uint64_t*)0x7fff001fed88 = v11367;

    // 0x180ec377c: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t774;
    *(uint8_t*)0x7fff001fece6 = t775;
    *(uint8_t*)0x7fff001fece5 = t776;
    *(uint8_t*)0x7fff001fece4 = t777;
    *(uint8_t*)0x7fff001fece3 = t778;
    *(uint8_t*)0x7fff001fece2 = t779;
    *(uint8_t*)0x7fff001fece1 = t780;
    *(uint64_t*)0x7fff001fece0 = v11464;

    // 0x180ec37e5: cmp ecx, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ec37fb: cmp edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec384b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11695;

    // 0x180ec38b7: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x61;
    *(uint8_t*)0x7fff001fee26 = 0x4e;
    *(uint8_t*)0x7fff001fee25 = 0xd4;
    *(uint8_t*)0x7fff001fee24 = 0x54;
    *(uint8_t*)0x7fff001fee23 = 0x1d;
    *(uint8_t*)0x7fff001fee22 = 0x13;
    *(uint8_t*)0x7fff001fee21 = 0x3;
    *(uint64_t*)0x7fff001fee20 = v11789;

    // 0x180ec38c9: mov dword ptr [rbp - 0x30], r10d
    *(uint32_t*)0x7fff001fee00 = 0x3d0;

    // 0x180ec38de: mov dword ptr [rbp - 0x70], r9d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x34;
    *(uint8_t*)0x7fff001fedc0 = 0x4c;
    *(uint32_t*)0x7fff001fedc0 = 0x344c;

    // 0x180ec3926: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11953;

    // 0x180ec393b: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11992;

    // 0x180ec3945: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v12007;

    // 0x180ec3954: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12034;

    // 0x180ec3971: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180ec398a: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180ec399f: mov dword ptr [rbp - 0x74], r15d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x180ec39a9: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec39c6: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180ec39cc: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec39d8: imul r12d, ebx
    *(bytes<0>*)<sym> = t781;

    // 0x180ec39e2: imul ebx, r8d
    *(bytes<0>*)<sym> = t782;

    // 0x180ec39ea: imul r8d, r11d
    *(bytes<0>*)<sym> = t783;

    // 0x180ec39f1: shl eax, 0xe
    *(bytes<0>*)<sym> = t784;

    // 0x180ec39f8: imul esi, r14d
    *(bytes<0>*)<sym> = t785;

    // 0x180ec39fe: shl edx, 0xe
    *(bytes<0>*)<sym> = t786;

    // 0x180ec3a01: add eax, ebx
    *(bytes<0>*)<sym> = t787;

    // 0x180ec3a06: add eax, edx
    *(bytes<0>*)<sym> = t788;

    // 0x180ec3a17: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t789;
    *(uint8_t*)0x7fff001fee06 = t790;
    *(uint8_t*)0x7fff001fee05 = t791;
    *(uint8_t*)0x7fff001fee04 = t792;
    *(uint8_t*)0x7fff001fee03 = t793;
    *(uint8_t*)0x7fff001fee02 = t794;
    *(uint8_t*)0x7fff001fee01 = t795;
    *(uint64_t*)0x7fff001fee00 = v12336;

    // 0x180ec3a25: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180ec3a3d: and r10d, r15d
    *(bytes<0>*)<sym> = t796;

    // 0x180ec3a40: and r13d, r15d
    *(bytes<0>*)<sym> = t797;

    // 0x180ec3a46: and edx, r15d
    *(bytes<0>*)<sym> = t797;

    // 0x180ec3a4c: imul r14d, r11d
    *(bytes<0>*)<sym> = t798;

    // 0x180ec3a5e: shr esi, 0xe
    *(bytes<0>*)<sym> = t799;

    // 0x180ec3a61: shr r8d, 0xe
    *(bytes<0>*)<sym> = t800;

    // 0x180ec3a68: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec3a72: cmp ebx, r10d
    *(bytes<0>*)<sym> = t801;

    // 0x180ec3a7c: imul ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t802;

    // 0x180ec3a80: mov dword ptr [rbp - 4], ebx
    *(uint8_t*)0x7fff001fee2f = t803;
    *(uint8_t*)0x7fff001fee2e = t804;
    *(uint8_t*)0x7fff001fee2d = t805;
    *(uint8_t*)0x7fff001fee2c = t806;
    *(uint32_t*)0x7fff001fee2c = v12503;

    // 0x180ec3a85: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec3a99: cmp eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec3a9f: adc r12d, r14d
    *(bytes<0>*)<sym> = t807;

    // 0x180ec3aa2: add r12d, esi
    *(bytes<0>*)<sym> = t808;

    // 0x180ec3aa5: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec3aa7: adc r12d, r8d
    *(bytes<0>*)<sym> = t809;

    // 0x180ec3aaa: cmp r13d, r10d
    *(bytes<0>*)<sym> = t810;

    // 0x180ec3abb: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = 0x14;
    *(uint8_t*)0x7fff001fee46 = 0x3;
    *(uint8_t*)0x7fff001fee45 = 0xfe;
    *(uint8_t*)0x7fff001fee44 = 0xb8;
    *(uint8_t*)0x7fff001fee43 = 0xc7;
    *(uint8_t*)0x7fff001fee42 = 0x51;
    *(uint8_t*)0x7fff001fee41 = 0x14;
    *(uint64_t*)0x7fff001fee40 = v12619;

    // 0x180ec3ac5: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t811;
    *(uint8_t*)0x7fff001fee7e = t812;
    *(uint8_t*)0x7fff001fee7d = t813;
    *(uint8_t*)0x7fff001fee7c = t814;
    *(uint8_t*)0x7fff001fee7b = t815;
    *(uint8_t*)0x7fff001fee7a = t816;
    *(uint8_t*)0x7fff001fee79 = t817;
    *(uint64_t*)0x7fff001fee78 = v12632;

    // 0x180ec3ad0: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t818;
    *(uint8_t*)0x7fff001feebe = t819;
    *(uint8_t*)0x7fff001feebd = t820;
    *(uint8_t*)0x7fff001feebc = t821;
    *(uint8_t*)0x7fff001feebb = t822;
    *(uint8_t*)0x7fff001feeba = t823;
    *(uint8_t*)0x7fff001feeb9 = t824;
    *(uint64_t*)0x7fff001feeb8 = v12645;

    // 0x180ec3adb: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t825;
    *(uint8_t*)0x7fff001feec6 = t826;
    *(uint8_t*)0x7fff001feec5 = t827;
    *(uint8_t*)0x7fff001feec4 = t828;
    *(uint8_t*)0x7fff001feec3 = t829;
    *(uint8_t*)0x7fff001feec2 = t830;
    *(uint8_t*)0x7fff001feec1 = t831;
    *(uint64_t*)0x7fff001feec0 = v12658;

    // 0x180ec3ae9: mov qword ptr [r14 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t832;
    *(uint8_t*)0x7fff001feee6 = t833;
    *(uint8_t*)0x7fff001feee5 = t834;
    *(uint8_t*)0x7fff001feee4 = t835;
    *(uint8_t*)0x7fff001feee3 = t836;
    *(uint8_t*)0x7fff001feee2 = t837;
    *(uint8_t*)0x7fff001feee1 = t838;
    *(uint64_t*)0x7fff001feee0 = v12671;

    // 0x180ec3af4: mov qword ptr [r14 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t839;
    *(uint8_t*)0x7fff001feefe = t840;
    *(uint8_t*)0x7fff001feefd = t841;
    *(uint8_t*)0x7fff001feefc = t842;
    *(uint8_t*)0x7fff001feefb = t843;
    *(uint8_t*)0x7fff001feefa = t844;
    *(uint8_t*)0x7fff001feef9 = t845;
    *(uint64_t*)0x7fff001feef8 = v12684;

    // 0x180ec3b02: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v12697;

    // 0x180ec3b10: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t846;
    *(uint8_t*)0x7fff001fef66 = t847;
    *(uint8_t*)0x7fff001fef65 = t848;
    *(uint8_t*)0x7fff001fef64 = t849;
    *(uint8_t*)0x7fff001fef63 = t850;
    *(uint8_t*)0x7fff001fef62 = t851;
    *(uint8_t*)0x7fff001fef61 = t852;
    *(uint64_t*)0x7fff001fef60 = v12710;

    // 0x180ec3b1e: mov qword ptr [r14 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t853;
    *(uint8_t*)0x7fff001fef7e = t854;
    *(uint8_t*)0x7fff001fef7d = t855;
    *(uint8_t*)0x7fff001fef7c = t856;
    *(uint8_t*)0x7fff001fef7b = t857;
    *(uint8_t*)0x7fff001fef7a = t858;
    *(uint8_t*)0x7fff001fef79 = t859;
    *(uint64_t*)0x7fff001fef78 = v12723;

    // 0x180ec3b25: adc r12d, r9d
    *(bytes<0>*)<sym> = t860;

    // 0x180ec3b28: add r12d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t861;

    // 0x180ec3c13: mov qword ptr [r14 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12842;

    // 0x180ec3c1a: mov qword ptr [r14 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v13012;

    // 0x180ec3c21: mov qword ptr [r14 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v13020;

    // 0x180ec3cf8: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x3f;
    *(uint8_t*)0x7fff001fefd9 = 0xfa;
    *(uint64_t*)0x7fff001fefd8 = v13265;

    // 0x180ec3d3c: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa6;
    *(uint8_t*)0x7fff001fefe6 = 0x3c;
    *(uint8_t*)0x7fff001fefe5 = 0x96;
    *(uint8_t*)0x7fff001fefe4 = 0xc4;
    *(uint8_t*)0x7fff001fefe3 = 0xe9;
    *(uint8_t*)0x7fff001fefe2 = 0x72;
    *(uint8_t*)0x7fff001fefe1 = 0x66;
    *(uint64_t*)0x7fff001fefe0 = v13320;

    // 0x180ec3d9f: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xb9;
    *(uint8_t*)0x7fff001fefee = 0x5d;
    *(uint8_t*)0x7fff001fefed = 0xe1;
    *(uint8_t*)0x7fff001fefec = 0xfa;
    *(uint8_t*)0x7fff001fefeb = 0x36;
    *(uint8_t*)0x7fff001fefea = 0xea;
    *(uint8_t*)0x7fff001fefe9 = 0xfd;
    *(uint64_t*)0x7fff001fefe8 = v13433;
```
