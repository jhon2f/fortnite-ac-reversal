# Devirtualized pseudocode — chain driver_1403ce9b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ce9b3` |
| seed | `0xa424840eb9172fa9` |
| insns_emulated | `3741` |
| expected_insns | `1222` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1332` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1139 |
| raw mem_writes | 6281 |
| stmts after lifting | 2590 |
| constant-only writes before fold | 1240 |
| constant-only writes after fold  | 1240 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 632 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff2f0
   rcx = 0x0
   rdx = 0xffffffffffffffff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1334
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = zext<?>(v2808)
    t3 = (v2840 * v2809)
    t4 = (v2930 - v2855)
    t5 = (v2946 + v2855)
    t6 = (v2965 + v2986)
    t7 = (v3038 * v2859)
    t8 = (v3058 - v3046)
    t9 = (v3074 + v3046)
   t10 = (v3082 + v3101)
   t11 = (v4404 * v4420)
   t12 = (v4385 + v4422)
   t13 = (v4428 - v4435)
   t14 = (v4435 + v3950)
   t15 = (v4517 * v4420)
   t16 = (v4543 - v4537)
   t17 = (v4545 - v3891)
   t18 = (v4553 - v4498)
   t19 = (v4561 + v4515)
   t20 = (v4529 - v4537)
   t21 = (v4585 + v4537)
   t22 = (v4577 - v4603)
   t23 = (v4593 + v4603)
   t24 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
   t25 = (v4650 + v4443)
   t26 = (v4412 - v4422)
   t27 = (v4660 - v4668)
   t28 = (v4451 + v4668)
   t29 = (v4730 - v4722)
   t30 = (v4740 + v4732)
   t31 = (v4752 + v4760)
   t32 = (v4787 ^ v4783)
   t33 = (v4789 * v4783)
   t34 = (v4800 >> 0x3c)
   t35 = (v4809 >> 0x20)
   t36 = (v4811 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
   t37 = (v4818 ^ v4796)
   t38 = (v4834 ^ v4832)
   t39 = (v4836 * v4832)
   t40 = (v4847 >> 0x3c)
   t41 = (v4856 >> 0x20)
   t42 = (v4858 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
   t43 = (v4825 * v4783)
   t44 = (v4865 ^ v4843)
   t45 = (v4876 * v4832)
   t46 = (v4883 ^ v4872)
   t47 = (v4896 ^ v4894)
   t48 = (v4900 * v4894)
   t49 = (v4911 >> 0x3c)
   t50 = (v4920 >> 0x20)
   t51 = (v4922 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
   t52 = (v4936 + v4887)
   t53 = (v4929 ^ v4907)
   t54 = (v4946 * v4894)
   t55 = (v4953 ^ v4872)
   t56 = (v4964 ^ v4957)
   t57 = (v4975 ^ v4973)
   t58 = (v4977 * v4973)
   t59 = (v4988 >> 0x3c)
   t60 = (v4997 >> 0x20)
   t61 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
   t62 = (v5006 ^ v4984)
   t63 = (v5013 * v4973)
   t64 = (v5020 ^ v4872)
   t65 = (v5031 ^ v5024)
   t66 = (v5033 | v4966)
   t67 = concat(0x0, ((v5052 == 1) ? 0x1 : 0x0))
   t68 = (v5058 ^ v5056)
   t69 = (v5060 * v5056)
   t70 = (v5071 >> 0x3c)
   t71 = (v5080 >> 0x20)
   t72 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t73 = (v5089 ^ v5067)
   t74 = (v5096 * v5056)
   t75 = (v5103 ^ v4872)
   t76 = concat(0x0, ((v5122 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5128)
   t78 = (v4938 * v5129)
   t79 = (v5151 - v5147)
   t80 = (v5153 * v4541)
   t81 = (v5161 + v5147)
   t82 = (v5177 ^ v5173)
   t83 = (v5179 * v5173)
   t84 = (v5190 >> 0x3c)
   t85 = (v5199 >> 0x20)
   t86 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
   t87 = (v5217 ^ v5215)
   t88 = (v5219 * v5215)
   t89 = (v5230 >> 0x3c)
   t90 = (v5239 >> 0x20)
   t91 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t92 = (v5208 ^ v5186)
   t93 = (v5255 * v5173)
   t94 = (v5248 ^ v5226)
   t95 = (v5266 * v5215)
   t96 = (v5273 ^ v5262)
   t97 = (v5284 ^ v5277)
   t98 = (v5295 ^ v5293)
   t99 = (v5297 * v5293)
  t100 = (v5308 >> 0x3c)
  t101 = (v5317 >> 0x20)
  t102 = (v5319 >> (zext<64>(extract<7:0>(v5310)) & 0x3f))
  t103 = (v5326 ^ v5304)
  t104 = (v5333 * v5293)
  t105 = (v5340 ^ v5262)
  t106 = (v5351 ^ v5344)
  t107 = (v5362 ^ v5360)
  t108 = (v5364 * v5360)
  t109 = (v5375 >> 0x3c)
  t110 = (v5384 >> 0x20)
  t111 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
  t112 = (v5353 | v5286)
  t113 = (v5393 ^ v5371)
  t114 = (v5407 * v5360)
  t115 = (v5414 ^ v5262)
  t116 = (v5425 ^ v5418)
  t117 = (v5469 - v5165)
  t118 = (v5427 | v5400)
  t119 = concat(0x0, ((v5495 == 1) ? 0x1 : 0x0))
  t120 = (v5503 ^ v5501)
  t121 = (v5505 * v5501)
  t122 = (v5516 >> 0x3c)
  t123 = (v5525 >> 0x20)
  t124 = (v5527 >> (zext<64>(extract<7:0>(v5518)) & 0x3f))
  t125 = zext<?>(v5541)
  t126 = (v5534 ^ v5512)
  t127 = (v5562 * v5501)
  t128 = (v5569 ^ v5262)
  t129 = (v5573 - v5165)
  t130 = (v5580 - v5479)
  t131 = (v5638 + v5588)
  t132 = (v5640 * v5549)
  t133 = (v5479 + v5869)
  t134 = (v5884 + v5165)
  t135 = (v5894 - v5886)
  t136 = (v6006 - v5165)
  t137 = (v6008 - v5479)
  t138 = (v6016 - v5869)
  t139 = (v6080 + v6032)
  t140 = (v6119 - v5165)
  t141 = (v6121 - v5479)
  t142 = (v6129 - v5869)
  t143 = (v6183 + v6175)
  t144 = (v5886 + v3597)
  t145 = (v6217 + v6209)
  t146 = (v6298 * v6300)
  t147 = (v6314 * v5129)
  t148 = (v6302 - v6320)
  t149 = (v6328 * v2809)
  t150 = (v6316 + v6336)
  t151 = (v6306 - v6340)
  t152 = (v6356 - v6320)
  t153 = (v6358 - v6336)
  t154 = (v6320 + v6336)
  t155 = (v6378 + v6374)
  t156 = (v6348 - v6374)
  t157 = (v6388 * v5542)
  t158 = (v6380 + v6407)
  t159 = zext<?>(v6443)
  t160 = zext<?>(v6446)
  t161 = zext<?>(v6454)
  t162 = zext<?>(v6463)
  t163 = zext<?>(v6466)
  t164 = zext<?>(v6477)
  t165 = zext<?>(v6488)
  t166 = (v6498 >> 0x1c)
  t167 = (v6507 >> 0x1b)
  t168 = zext<?>(v6516)
  t169 = zext<?>(v6535)
  t170 = zext<?>(v6542)
  t171 = concat(0x0, ((v6559 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6569)
  t173 = zext<?>(v6589)
  t174 = zext<?>(v6598)
  t175 = zext<?>(v6607)
  t176 = zext<?>(v6616)
  t177 = zext<?>(v6625)
  t178 = concat(0x0, ((v6646 == 0) ? 0x1 : 0x0))
  t179 = concat(0x0, (((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v6697)
  t182 = zext<?>(v6700)
  t183 = zext<?>(v6711)
  t184 = zext<?>(v6722)
  t185 = zext<?>(v6741)
  t186 = zext<?>(v6749)
  t187 = zext<?>(v6760)
  t188 = zext<?>(v6768)
  t189 = zext<?>(v6779)
  t190 = zext<?>(v6787)
  t191 = zext<?>(v6796)
  t192 = zext<?>(v6809)
  t193 = (v6797 << 0x1c)
  t194 = (v6817 | v6824)
  t195 = concat(extract<63:8>(v6761), ((v6839 == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, (((v6646 == 0) ? 0x1 : 0x0) & ((v6839 == 1) ? 0x1 : 0x0)))
  t197 = concat(0x1, ((v6854 == 1) ? 0x1 : 0x0))
  t198 = concat(0x1, (((v6854 == 1) ? 0x1 : 0x0) | (((v6646 == 0) ? 0x1 : 0x0) & ((v6839 == 1) ? 0x1 : 0x0))))
  t199 = zext<?>(v6869)
  t200 = zext<?>(v6878)
  t201 = concat(0x0, ((v6892 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, ((((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0) & ((v6892 == 1) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v6810), (((~(v6905) & ~(v6909)) == 1) ? 0x1 : 0x0))
  t204 = concat(extract<63:8>(v6810), ((((~(v6905) & ~(v6909)) == 1) ? 0x1 : 0x0) | ((((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0) & ((v6892 == 1) ? 0x1 : 0x0))))
  t205 = (v6826 & v6920)
  t206 = (v6922 - v6320)
  t207 = concat(0x1, ((((v6854 == 1) ? 0x1 : 0x0) | (((v6646 == 0) ? 0x1 : 0x0) & ((v6839 == 1) ? 0x1 : 0x0))) - ((((~(v6905) & ~(v6909)) == 1) ? 0x1 : 0x0) | ((((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0) & ((v6892 == 1) ? 0x1 : 0x0)))))
  t208 = zext<?>(v6946)
  t209 = (v6947 << 0x38)
  t210 = (v6929 + v6949)
  t211 = (v6956 - v6336)
  t212 = (v6964 - v6374)
  t213 = (v6972 - v6980)
  t214 = (v6990 - v6980)
  t215 = (v7065 * v7067)
  t216 = (v7067 - v7073)
  t217 = (v7083 * v7075)
  t218 = (v7073 + v7085)
  t219 = (v7069 - v7089)
  t220 = (v7097 * v2809)
  t221 = (v7089 + v7105)
  t222 = (v7105 + v7085)
  t223 = (v7075 - v7117)
  t224 = (v6712 << 0x1c)
  t225 = (v7133 | v6824)
  t226 = zext<?>(v7151)
  t227 = zext<?>(v7156)
  t228 = (v7164 - v7109)
  t229 = (v7125 - v7174)
  t230 = (v7186 * v5542)
  t231 = (v7109 + v7174)
  t232 = (v7192 + v7188)
  t233 = -(v7109)
  t234 = (v7229 >> 0x38)
  t235 = (v7227 >> 0x37)
  t236 = concat(extract<63:8>(v7238), (extract<7:0>(v7238) & 0x23))
  t237 = concat(0xa0561, ((v7258 == 1) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v7147), ((v7271 == 1) ? 0x1 : 0x0))
  t239 = concat(0x0, (((v6559 == 1) ? 0x1 : 0x0) & ((v7271 == 1) ? 0x1 : 0x0)))
  t240 = concat(0x0, ((((v6559 == 1) ? 0x1 : 0x0) & ((v7271 == 1) ? 0x1 : 0x0)) | ((v7258 == 1) ? 0x1 : 0x0)))
  t241 = concat(extract<63:8>(v7157), (((~(v7291) & ~(v7295)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v7301)
  t243 = zext<?>(v7310)
  t244 = concat(extract<63:8>(v7311), ((v7324 == 1) ? 0x1 : 0x0))
  t245 = concat(0x0, ((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v7324 == 1) ? 0x1 : 0x0)))
  t246 = concat(0x0, (((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v7324 == 1) ? 0x1 : 0x0)) | (((~(v7291) & ~(v7295)) == 1) ? 0x1 : 0x0)))
  t247 = concat(0x0, ((((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v7324 == 1) ? 0x1 : 0x0)) | (((~(v7291) & ~(v7295)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7238) & 0x23)))
  t248 = concat(0x0, (((((v6559 == 1) ? 0x1 : 0x0) & ((v7271 == 1) ? 0x1 : 0x0)) | ((v7258 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7231)))
  t249 = concat(0x0, ((((((v6559 == 1) ? 0x1 : 0x0) & ((v7271 == 1) ? 0x1 : 0x0)) | ((v7258 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7231)) - ((((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v7324 == 1) ? 0x1 : 0x0)) | (((~(v7291) & ~(v7295)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7238) & 0x23))))
  t250 = (v7140 & v7366)
  t251 = concat(0x0, (((((((v6559 == 1) ? 0x1 : 0x0) & ((v7271 == 1) ? 0x1 : 0x0)) | ((v7258 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7231)) - ((((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v7324 == 1) ? 0x1 : 0x0)) | (((~(v7291) & ~(v7295)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7238) & 0x23))) + 0x91))
  t252 = zext<?>(v7384)
  t253 = (v7385 << 0x38)
  t254 = (v7368 | v7387)
  t255 = (v7394 >> 0xf)
  t256 = (v7408 - v7174)
  t257 = (v7410 - v7188)
  t258 = (v7418 + v7401)
  t259 = (v7178 - v7188)
  t260 = concat(extract<63:8>(v7490), (extract<7:0>(v2808) ^ 0x1))
  t261 = zext<?>(v7500)
  t262 = (v7503 | v7510)
  t263 = (v7512 | v7519)
  t264 = (v7528 * v7482)
  t265 = (v7541 * v7535)
  t266 = (v7543 + v7484)
  t267 = (v7535 * v7478)
  t268 = (v7559 + v7555)
  t269 = (v7563 + v4637)
  t270 = (v7603 | v7488)
  t271 = (v7605 | v7510)
  t272 = (v7630 | v7637)
  t273 = (v7655 * v7595)
  t274 = zext<?>(v7680)
  t275 = zext<?>(v7688)
  t276 = zext<?>(v7705)
  t277 = zext<?>(v7708)
  t278 = zext<?>(v7716)
  t279 = (v7731 >> 0x1f)
  t280 = zext<?>(v7742)
  t281 = zext<?>(v7745)
  t282 = zext<?>(v7762)
  t283 = zext<?>(v7765)
  t284 = concat(0x0, (((~(v7799) & ~(v7803)) == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v7817)
  t286 = zext<?>(v7833)
  t287 = zext<?>(v7842)
  t288 = (v7834 << 0x1f)
  t289 = (v7864 >> 0x3e)
  t290 = concat(0x0, extract<7:0>(v7866))
  t291 = concat(extract<63:8>(v7989), (((~(v7968) & ~(v7972)) == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v8037)
  t293 = zext<?>(v8046)
  t294 = concat(extract<63:8>(v7583), ((v8060 == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, ((((~(v7799) & ~(v7803)) == 1) ? 0x1 : 0x0) & ((v8060 == 1) ? 0x1 : 0x0)))
  t296 = concat(0x0, (((((~(v7799) & ~(v7803)) == 1) ? 0x1 : 0x0) & ((v8060 == 1) ? 0x1 : 0x0)) | (((~(v7968) & ~(v7972)) == 1) ? 0x1 : 0x0)))
  t297 = concat(0x0, ((((((~(v7799) & ~(v7803)) == 1) ? 0x1 : 0x0) & ((v8060 == 1) ? 0x1 : 0x0)) | (((~(v7968) & ~(v7972)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7866)))
  t298 = concat(0x0, (extract<7:0>(v7866) - ((((((~(v7799) & ~(v7803)) == 1) ? 0x1 : 0x0) & ((v8060 == 1) ? 0x1 : 0x0)) | (((~(v7968) & ~(v7972)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7866))))
  t299 = (v8112 & v7857)
  t300 = zext<?>(v8122)
  t301 = (v8123 << 0x3e)
  t302 = (v8114 | v8125)
  t303 = (v8139 - v8132)
  t304 = (v8149 * v8141)
  t305 = (v8159 - v8132)
  t306 = (v8166 - v8151)
  t307 = (v8182 + v8174)
  t308 = (v8132 + v8151)
  t309 = (v8200 - v8151)
  t310 = (v8192 + v8212)
  t311 = (v8202 - v8212)
  t312 = (v8224 * v8236)
  t313 = (v8243 + v8216)
  t314 = (v8326 * v8247)
  t315 = (v8334 + v8318)
  t316 = (v8359 - v8366)
  t317 = (v8376 + v8368)
  t318 = (v8366 - v8450)
  t319 = (v8685 * v8687)
  t320 = (v8687 - v8693)
  t321 = (v8703 * v8705)
  t322 = (v8693 + v8707)
  t323 = (v8689 - v8711)
  t324 = (v8719 * v8727)
  t325 = (v8678 - v8711)
  t326 = (v8733 - v8729)
  t327 = (v8751 + v8743)
  t328 = (v8707 + v8729)
  t329 = (v8695 - v8761)
  t330 = -(v8741)
  t331 = (v8741 + v8729)
  t332 = (v8779 - v8729)
  t333 = (v8787 + v8799)
  t334 = (v8769 - v8799)
  t335 = (v8789 - v8799)
  t336 = (v8827 * v8590)
  t337 = (v8803 + v8829)
  t338 = (v8819 - v8829)
  t339 = (v8811 - v8829)
  t340 = (v8977 * v8705)
  t341 = (v8983 * v8705)
  t342 = (v8989 + v8985)
  t343 = (v8991 * v8727)
  t344 = (v8985 - v8999)
  t345 = (v9011 + v9003)
  t346 = (v9003 - v9021)
  t347 = (v9033 + v9025)
  t348 = (v9035 * v8590)
  t349 = (v9025 - v9043)
  t350 = (v9055 + v9047)
  t351 = (v9077 + v9069)
  t352 = (v9099 + v9091)
  t353 = (v8979 + v2973)
  t354 = (v9113 + v8999)
  t355 = (v9121 + v9021)
  t356 = (v9129 + v9043)
  t357 = (v9169 + v9161)
  t358 = (v9171 + v6279)
  t359 = extract<63:56>(v2048)
  t360 = extract<55:48>(v2048)
  t361 = extract<47:40>(v2048)
  t362 = extract<39:32>(v2048)
  t363 = extract<31:24>(v2048)
  t364 = extract<23:16>(v2048)
  t365 = extract<15:8>(v2048)
  t366 = extract<63:56>(v2050)
  t367 = extract<55:48>(v2050)
  t368 = extract<47:40>(v2050)
  t369 = extract<39:32>(v2050)
  t370 = extract<31:24>(v2050)
  t371 = extract<23:16>(v2050)
  t372 = extract<15:8>(v2050)
  t373 = extract<63:56>(v2054)
  t374 = extract<55:48>(v2054)
  t375 = extract<47:40>(v2054)
  t376 = extract<39:32>(v2054)
  t377 = extract<31:24>(v2054)
  t378 = extract<23:16>(v2054)
  t379 = extract<15:8>(v2054)
  t380 = extract<63:56>(v2058)
  t381 = extract<55:48>(v2058)
  t382 = extract<47:40>(v2058)
  t383 = extract<39:32>(v2058)
  t384 = extract<31:24>(v2058)
  t385 = extract<23:16>(v2058)
  t386 = extract<15:8>(v2058)
  t387 = extract<63:56>(v2056)
  t388 = extract<55:48>(v2056)
  t389 = extract<47:40>(v2056)
  t390 = extract<39:32>(v2056)
  t391 = extract<31:24>(v2056)
  t392 = extract<23:16>(v2056)
  t393 = extract<15:8>(v2056)
  t394 = extract<63:56>(v2051)
  t395 = extract<55:48>(v2051)
  t396 = extract<47:40>(v2051)
  t397 = extract<39:32>(v2051)
  t398 = extract<31:24>(v2051)
  t399 = extract<23:16>(v2051)
  t400 = extract<15:8>(v2051)
  t401 = extract<63:56>(v2053)
  t402 = extract<55:48>(v2053)
  t403 = extract<47:40>(v2053)
  t404 = extract<39:32>(v2053)
  t405 = extract<31:24>(v2053)
  t406 = extract<23:16>(v2053)
  t407 = extract<15:8>(v2053)
  t408 = extract<63:56>(v2055)
  t409 = extract<55:48>(v2055)
  t410 = extract<47:40>(v2055)
  t411 = extract<39:32>(v2055)
  t412 = extract<31:24>(v2055)
  t413 = extract<23:16>(v2055)
  t414 = extract<15:8>(v2055)
  t415 = extract<63:56>(v2057)
  t416 = extract<55:48>(v2057)
  t417 = extract<47:40>(v2057)
  t418 = extract<39:32>(v2057)
  t419 = extract<31:24>(v2057)
  t420 = extract<23:16>(v2057)
  t421 = extract<15:8>(v2057)
  t422 = extract<63:56>(v2403)
  t423 = extract<55:48>(v2403)
  t424 = extract<47:40>(v2403)
  t425 = extract<39:32>(v2403)
  t426 = extract<31:24>(v2403)
  t427 = extract<23:16>(v2403)
  t428 = extract<15:8>(v2403)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2049)
  t437 = extract<55:48>(v2049)
  t438 = extract<47:40>(v2049)
  t439 = extract<39:32>(v2049)
  t440 = extract<31:24>(v2049)
  t441 = extract<23:16>(v2049)
  t442 = extract<15:8>(v2049)
  t443 = extract<31:0>(v2403)
  t444 = (v2794 >> 0x1f)
  t445 = extract<63:56>(v2809)
  t446 = extract<55:48>(v2809)
  t447 = extract<47:40>(v2809)
  t448 = extract<39:32>(v2809)
  t449 = extract<31:24>(v2808)
  t450 = extract<23:16>(v2808)
  t451 = extract<15:8>(v2808)
  t452 = extract<63:56>(v3610)
  t453 = extract<55:48>(v3610)
  t454 = extract<47:40>(v3610)
  t455 = extract<39:32>(v3610)
  t456 = extract<31:24>(v3610)
  t457 = extract<23:16>(v3610)
  t458 = extract<15:8>(v3610)
  t459 = extract<63:56>(v3623)
  t460 = extract<55:48>(v3623)
  t461 = extract<47:40>(v3623)
  t462 = extract<39:32>(v3623)
  t463 = extract<31:24>(v3623)
  t464 = extract<23:16>(v3623)
  t465 = extract<15:8>(v3623)
  t466 = extract<63:56>(v3649)
  t467 = extract<55:48>(v3649)
  t468 = extract<47:40>(v3649)
  t469 = extract<39:32>(v3649)
  t470 = extract<31:24>(v3649)
  t471 = extract<23:16>(v3649)
  t472 = extract<15:8>(v3649)
  t473 = extract<63:56>(v3662)
  t474 = extract<55:48>(v3662)
  t475 = extract<47:40>(v3662)
  t476 = extract<39:32>(v3662)
  t477 = extract<31:24>(v3662)
  t478 = extract<23:16>(v3662)
  t479 = extract<15:8>(v3662)
  t480 = extract<63:56>(v3675)
  t481 = extract<55:48>(v3675)
  t482 = extract<47:40>(v3675)
  t483 = extract<39:32>(v3675)
  t484 = extract<31:24>(v3675)
  t485 = extract<23:16>(v3675)
  t486 = extract<15:8>(v3675)
  t487 = extract<63:56>(v3688)
  t488 = extract<55:48>(v3688)
  t489 = extract<47:40>(v3688)
  t490 = extract<39:32>(v3688)
  t491 = extract<31:24>(v3688)
  t492 = extract<23:16>(v3688)
  t493 = extract<15:8>(v3688)
  t494 = extract<63:56>(v3701)
  t495 = extract<55:48>(v3701)
  t496 = extract<47:40>(v3701)
  t497 = extract<39:32>(v3701)
  t498 = extract<31:24>(v3701)
  t499 = extract<23:16>(v3701)
  t500 = extract<15:8>(v3701)
  t501 = extract<63:56>(v3714)
  t502 = extract<55:48>(v3714)
  t503 = extract<47:40>(v3714)
  t504 = extract<39:32>(v3714)
  t505 = extract<31:24>(v3714)
  t506 = extract<23:16>(v3714)
  t507 = extract<15:8>(v3714)
  t508 = extract<63:56>(v3727)
  t509 = extract<55:48>(v3727)
  t510 = extract<47:40>(v3727)
  t511 = extract<39:32>(v3727)
  t512 = extract<31:24>(v3727)
  t513 = extract<23:16>(v3727)
  t514 = extract<15:8>(v3727)
  t515 = extract<63:56>(v3766)
  t516 = extract<55:48>(v3766)
  t517 = extract<47:40>(v3766)
  t518 = extract<39:32>(v3766)
  t519 = extract<31:24>(v3766)
  t520 = extract<23:16>(v3766)
  t521 = extract<15:8>(v3766)
  t522 = extract<63:56>(v4694)
  t523 = extract<55:48>(v4694)
  t524 = extract<47:40>(v4694)
  t525 = extract<39:32>(v4694)
  t526 = extract<31:24>(v4694)
  t527 = extract<23:16>(v4694)
  t528 = extract<15:8>(v4694)
  t529 = extract<63:56>(v4764)
  t530 = extract<55:48>(v4764)
  t531 = extract<47:40>(v4764)
  t532 = extract<39:32>(v4764)
  t533 = extract<31:24>(v4764)
  t534 = extract<23:16>(v4764)
  t535 = extract<15:8>(v4764)
  t536 = (v5107 - v5114)
  t537 = (extract<31:0>(v5126) & extract<31:0>(v5054))
  t538 = extract<63:56>(v5129)
  t539 = extract<55:48>(v5129)
  t540 = extract<47:40>(v5129)
  t541 = extract<39:32>(v5129)
  t542 = extract<31:24>(v5128)
  t543 = extract<23:16>(v5128)
  t544 = extract<15:8>(v5128)
  t545 = (extract<31:0>(v5499) & 0x1)
  t546 = extract<63:56>(v5542)
  t547 = extract<55:48>(v5542)
  t548 = extract<47:40>(v5542)
  t549 = extract<39:32>(v5542)
  t550 = extract<31:24>(v5541)
  t551 = extract<23:16>(v5541)
  t552 = extract<15:8>(v5541)
  t553 = extract<63:56>(v6279)
  t554 = extract<55:48>(v6279)
  t555 = extract<47:40>(v6279)
  t556 = extract<39:32>(v6279)
  t557 = extract<31:24>(v6279)
  t558 = extract<23:16>(v6279)
  t559 = extract<15:8>(v6279)
  t560 = extract<63:56>(v6388)
  t561 = extract<55:48>(v6388)
  t562 = extract<47:40>(v6388)
  t563 = extract<39:32>(v6388)
  t564 = extract<31:24>(v6388)
  t565 = extract<23:16>(v6388)
  t566 = extract<15:8>(v6388)
  t567 = extract<63:56>(v6407)
  t568 = extract<55:48>(v6407)
  t569 = extract<47:40>(v6407)
  t570 = extract<39:32>(v6407)
  t571 = extract<31:24>(v6407)
  t572 = extract<23:16>(v6407)
  t573 = extract<15:8>(v6407)
  t574 = extract<63:56>(v6422)
  t575 = extract<55:48>(v6422)
  t576 = extract<47:40>(v6422)
  t577 = extract<39:32>(v6422)
  t578 = extract<31:24>(v6422)
  t579 = extract<23:16>(v6422)
  t580 = extract<15:8>(v6422)
  t581 = extract<31:0>(v6441)
  t582 = (v6443 & 0x1d110c2)
  t583 = (v6446 + v6446)
  t584 = (v6463 - v6454)
  t585 = (v6466 + 0x9d110c2)
  t586 = (v6477 & 0xfffffff)
  t587 = (extract<31:0>(v6509) & 0x40ac377)
  t588 = extract<63:56>(v6517)
  t589 = extract<55:48>(v6517)
  t590 = extract<47:40>(v6517)
  t591 = extract<39:32>(v6517)
  t592 = extract<31:24>(v6516)
  t593 = extract<23:16>(v6516)
  t594 = extract<15:8>(v6516)
  t595 = extract<31:0>((v6441 + v6475))
  t596 = (v6535 & 0xfffffff)
  t597 = (v6542 - 0x9d110c2)
  t598 = (extract<31:0>(v6567) + extract<31:0>(v6565))
  t599 = extract<63:56>(v6570)
  t600 = extract<55:48>(v6570)
  t601 = extract<47:40>(v6570)
  t602 = extract<39:32>(v6570)
  t603 = extract<31:24>(v6569)
  t604 = extract<23:16>(v6569)
  t605 = extract<15:8>(v6569)
  t606 = (v6569 - v6516)
  t607 = -(v6454)
  t608 = (v6598 + extract<31:0>(v6538))
  t609 = (v6607 + 0x9d110c1)
  t610 = (v6616 & 0xfffffff)
  t611 = (v6625 - 0xfffffff)
  t612 = extract<63:56>(v6496)
  t613 = extract<55:48>(v6496)
  t614 = extract<47:40>(v6496)
  t615 = extract<39:32>(v6496)
  t616 = extract<31:24>(v6488)
  t617 = extract<23:16>(v6488)
  t618 = extract<15:8>(v6488)
  t619 = (v6488 - v6625)
  t620 = (v6488 - v6542)
  t621 = extract<31:0>((v6650 + v6590))
  t622 = (v6589 - extract<31:0>(v6695))
  t623 = (v6700 + 0xa0561bb)
  t624 = (v6711 & 0xfffffff)
  t625 = extract<31:24>(v6722)
  t626 = extract<23:16>(v6722)
  t627 = extract<15:8>(v6722)
  t628 = extract<7:0>(v6722)
  t629 = (v6711 | 0x1ff)
  t630 = (v6697 - extract<31:0>(v6695))
  t631 = (v6749 & 0xfffffff)
  t632 = (v6749 + 0xa0563ba)
  t633 = (v6768 & 0xfffffff)
  t634 = (v6768 - extract<31:0>(v6678))
  t635 = (v6787 - v6741)
  t636 = (v6796 & 0xfffffff)
  t637 = (v6760 - 0x5fa9e45)
  t638 = (v6779 - 0x1ff)
  t639 = (v6741 + extract<31:0>(v6678))
  t640 = -(v6869)
  t641 = (v6878 & 0xfffffff)
  t642 = (v6809 - v6779)
  t643 = ((((v6854 == 1) ? 0x1 : 0x0) | (((v6646 == 0) ? 0x1 : 0x0) & ((v6839 == 1) ? 0x1 : 0x0))) - ((((~(v6905) & ~(v6909)) == 1) ? 0x1 : 0x0) | ((((~(v6672) & ~(v6676)) == 1) ? 0x1 : 0x0) & ((v6892 == 1) ? 0x1 : 0x0))))
  t644 = zext<?>(v6945)
  t645 = extract<63:56>(v7046)
  t646 = extract<55:48>(v7046)
  t647 = extract<47:40>(v7046)
  t648 = extract<39:32>(v7046)
  t649 = extract<31:24>(v7046)
  t650 = extract<23:16>(v7046)
  t651 = extract<15:8>(v7046)
  t652 = extract<31:0>((v7147 + v7149))
  t653 = (v7151 & 0xfffffff)
  t654 = (v7156 - 0xa0561bb)
  t655 = (v6569 & 0xfffffff)
  t656 = (v6722 - v7156)
  t657 = (v6516 + extract<31:0>(v6695))
  t658 = -(v7301)
  t659 = (v7310 & 0xfffffff)
  t660 = (((((((v6559 == 1) ? 0x1 : 0x0) & ((v7271 == 1) ? 0x1 : 0x0)) | ((v7258 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7231)) - ((((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v7324 == 1) ? 0x1 : 0x0)) | (((~(v7291) & ~(v7295)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7238) & 0x23))) + 0x91)
  t661 = zext<?>(v7383)
  t662 = (extract<7:0>(v2808) ^ 0x1)
  t663 = zext<?>(v7499)
  t664 = extract<63:56>(v7605)
  t665 = extract<55:48>(v7605)
  t666 = extract<47:40>(v7605)
  t667 = extract<39:32>(v7605)
  t668 = extract<31:24>(v7605)
  t669 = extract<23:16>(v7605)
  t670 = extract<15:8>(v7605)
  t671 = extract<63:56>(v7637)
  t672 = extract<55:48>(v7637)
  t673 = extract<47:40>(v7637)
  t674 = extract<39:32>(v7637)
  t675 = extract<31:0>(v7678)
  t676 = (v7705 & 0x7fffffff)
  t677 = (v7688 & 0x7fffffff)
  t678 = extract<31:0>(v7735)
  t679 = (v7742 & 0x7fffffff)
  t680 = -(v7716)
  t681 = (v7762 & 0x7fffffff)
  t682 = -(extract<31:0>(v7805))
  t683 = (0x7fffffff & v7833)
  t684 = extract<63:56>(v7922)
  t685 = extract<55:48>(v7922)
  t686 = extract<47:40>(v7922)
  t687 = extract<39:32>(v7922)
  t688 = extract<31:24>(v7922)
  t689 = extract<23:16>(v7922)
  t690 = extract<15:8>(v7922)
  t691 = (v7842 - v7817)
  t692 = extract<63:56>(v7976)
  t693 = extract<55:48>(v7976)
  t694 = extract<47:40>(v7976)
  t695 = extract<39:32>(v7976)
  t696 = extract<31:24>(v7976)
  t697 = extract<23:16>(v7976)
  t698 = extract<15:8>(v7976)
  t699 = extract<63:56>(v7989)
  t700 = extract<55:48>(v7989)
  t701 = extract<47:40>(v7989)
  t702 = extract<39:32>(v7989)
  t703 = extract<31:24>(v7989)
  t704 = extract<23:16>(v7989)
  t705 = extract<15:8>(v7989)
  t706 = extract<63:56>(v7470)
  t707 = extract<55:48>(v7470)
  t708 = extract<47:40>(v7470)
  t709 = extract<39:32>(v7470)
  t710 = extract<31:24>(v7470)
  t711 = extract<23:16>(v7470)
  t712 = extract<15:8>(v7470)
  t713 = extract<63:56>(v7583)
  t714 = extract<55:48>(v7583)
  t715 = extract<47:40>(v7583)
  t716 = extract<39:32>(v7583)
  t717 = extract<31:24>(v7583)
  t718 = extract<23:16>(v7583)
  t719 = extract<15:8>(v7583)
  t720 = extract<63:56>(v7666)
  t721 = extract<55:48>(v7666)
  t722 = extract<47:40>(v7666)
  t723 = extract<39:32>(v7666)
  t724 = extract<31:24>(v7666)
  t725 = extract<23:16>(v7666)
  t726 = extract<15:8>(v7666)
  t727 = (v7765 + extract<31:0>(v7805))
  t728 = -(v8037)
  t729 = (v8046 & 0x7fffffff)
  t730 = (extract<7:0>(v7866) - ((((((~(v7799) & ~(v7803)) == 1) ? 0x1 : 0x0) & ((v8060 == 1) ? 0x1 : 0x0)) | (((~(v7968) & ~(v7972)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7866)))
  t731 = zext<?>(v8121)
  t732 = extract<63:56>(v8249)
  t733 = extract<55:48>(v8249)
  t734 = extract<47:40>(v8249)
  t735 = extract<39:32>(v8249)
  t736 = extract<31:24>(v8249)
  t737 = extract<23:16>(v8249)
  t738 = extract<15:8>(v8249)
  t739 = extract<63:56>(v8338)
  t740 = extract<55:48>(v8338)
  t741 = extract<47:40>(v8338)
  t742 = extract<39:32>(v8338)
  t743 = extract<31:24>(v8338)
  t744 = extract<23:16>(v8338)
  t745 = extract<15:8>(v8338)
  t746 = extract<63:56>(v8392)
  t747 = extract<55:48>(v8392)
  t748 = extract<47:40>(v8392)
  t749 = extract<39:32>(v8392)
  t750 = extract<31:24>(v8392)
  t751 = extract<23:16>(v8392)
  t752 = extract<15:8>(v8392)
  t753 = extract<63:56>(v8472)
  t754 = extract<55:48>(v8472)
  t755 = extract<47:40>(v8472)
  t756 = extract<39:32>(v8472)
  t757 = extract<31:24>(v8472)
  t758 = extract<23:16>(v8472)
  t759 = extract<15:8>(v8472)
  t760 = extract<63:56>(v8464)
  t761 = extract<55:48>(v8464)
  t762 = extract<47:40>(v8464)
  t763 = extract<39:32>(v8464)
  t764 = extract<31:24>(v8464)
  t765 = extract<23:16>(v8464)
  t766 = extract<15:8>(v8464)
  t767 = extract<63:56>(v8883)
  t768 = extract<55:48>(v8883)
  t769 = extract<47:40>(v8883)
  t770 = extract<39:32>(v8883)
  t771 = extract<31:24>(v8883)
  t772 = extract<23:16>(v8883)
  t773 = extract<15:8>(v8883)
  t774 = extract<7:0>(v9245)
  t775 = (0x2 * extract<7:0>(v9245))
  t776 = (0x3 * extract<7:0>(v9245))
  t777 = (0x4 * extract<7:0>(v9245))
  t778 = (0x5 * extract<7:0>(v9245))
  t779 = (0x6 * extract<7:0>(v9245))
  t780 = (0x7 * extract<7:0>(v9245))
  t781 = (0x8 * extract<7:0>(v9245))
  t782 = (0x9 * extract<7:0>(v9245))
  t783 = (0xa * extract<7:0>(v9245))
  t784 = (0xb * extract<7:0>(v9245))
  t785 = (0xc * extract<7:0>(v9245))
  t786 = (0xd * extract<7:0>(v9245))
  t787 = (0xe * extract<7:0>(v9245))
  t788 = (0xf * extract<7:0>(v9245))
  t789 = (0x10 * extract<7:0>(v9245))
  t790 = (0x11 * extract<7:0>(v9245))
  t791 = (0x12 * extract<7:0>(v9245))
  t792 = (0x13 * extract<7:0>(v9245))
  t793 = (0x14 * extract<7:0>(v9245))
  t794 = (0x15 * extract<7:0>(v9245))
  t795 = (0x16 * extract<7:0>(v9245))
  t796 = (0x17 * extract<7:0>(v9245))
  t797 = (0x18 * extract<7:0>(v9245))
  t798 = (0x19 * extract<7:0>(v9245))
  t799 = (0x1a * extract<7:0>(v9245))
  t800 = (0x1b * extract<7:0>(v9245))
  t801 = (0x1c * extract<7:0>(v9245))
  t802 = (0x1d * extract<7:0>(v9245))
  t803 = (0x1e * extract<7:0>(v9245))
  t804 = (0x1f * extract<7:0>(v9245))
  t805 = (0x20 * extract<7:0>(v9245))
  t806 = (0x21 * extract<7:0>(v9245))
  t807 = (0x22 * extract<7:0>(v9245))
  t808 = (0x23 * extract<7:0>(v9245))
  t809 = (0x24 * extract<7:0>(v9245))
  t810 = (0x25 * extract<7:0>(v9245))
  t811 = (0x26 * extract<7:0>(v9245))
  t812 = (0x27 * extract<7:0>(v9245))
  t813 = (0x28 * extract<7:0>(v9245))
  t814 = (0x29 * extract<7:0>(v9245))
  t815 = (0x2a * extract<7:0>(v9245))
  t816 = (0x2b * extract<7:0>(v9245))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14297858d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142050d3f: mov rbp, rsp
    rbp = v2770;

    // 0x142050d49: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142050d51: mov edx, dword ptr [r12 + 0x150]
    rdx = t1;

    // 0x142050d59: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142050d6e: shr edx, 0x1f
    rdx = t2;

    // 0x142050d78: mov rsi, rax
    rsi = v2816;

    // 0x142050d7b: mov r8, rax
    r8 = v2816;

    // 0x142050d92: mov r11, rsi
    r11 = v2822;

    // 0x142050d99: imul rcx, rdx
    rcx = t3;

    // 0x142050d9d: mov r9, rdx
    r9 = v2809;

    // 0x142050dcf: mov rdx, r10
    rdx = v2905;

    // 0x142050dd2: mov r15, r10
    r15 = v2905;

    // 0x142050ddf: sub rax, rcx
    rax = t4;

    // 0x142050de9: add rbx, rcx
    rbx = t5;

    // 0x142050dec: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142050dfb: imul rax, rsi
    rax = v2938;

    // 0x142050dff: add rbx, rax
    rbx = t6;

    // 0x142050e0f: mov rcx, r8
    rcx = v2820;

    // 0x142050e29: imul rcx, r9
    rcx = t7;

    // 0x142050e33: sub rax, rcx
    rax = t8;

    // 0x142050e39: add r10, rcx
    r10 = t9;

    // 0x142050e40: imul rax, rsi
    rax = v3066;

    // 0x142050e44: add r10, rax
    r10 = t10;

    // 0x142050e72: imul r13, rsi
    r13 = v3162;

    // 0x142050eaf: mov r15, r12
    r15 = v2673;

    // 0x142050ebf: mov rdi, r11
    rdi = v2842;

    // 0x142050ec5: mov r8, qword ptr [r15 + 0xf0]
    r8 = v2406;

    // 0x142050ed6: mov rax, r8
    rax = v3274;

    // 0x142050ed9: xor rax, rdx
    rax = v3276;

    // 0x142050ee0: mov rcx, rax
    rcx = v3287;

    // 0x142050ee7: mov rsi, rax
    rsi = v3287;

    // 0x142050f0f: mov rdx, r8
    rdx = v3274;

    // 0x142050f12: xor rdx, rax
    rdx = v3337;

    // 0x142050f19: mov rcx, rdx
    rcx = v3348;

    // 0x142050f20: mov rdi, rdx
    rdi = v3348;

    // 0x142050f4b: mov rax, r8
    rax = v3274;

    // 0x142050f55: xor rax, r11
    rax = v3404;

    // 0x142050f5c: mov rcx, rax
    rcx = v3426;

    // 0x142050f63: mov rdi, rax
    rdi = v3426;

    // 0x142050f77: mov r9, rsi
    r9 = v3333;

    // 0x142050f8d: or rax, rdx
    rax = v3397;

    // 0x142050fa5: xor r8, rax
    r8 = v3520;

    // 0x142050fac: mov rcx, r8
    rcx = v3529;

    // 0x142050fb3: mov rsi, r8
    rsi = v3529;

    // 0x142050fdb: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x142050fe5: mov rax, qword ptr [r15 + 8]
    rax = v2048;

    // 0x142050fed: mov rax, qword ptr [r15 + 0x30]
    rax = v2050;

    // 0x142051000: mov rax, qword ptr [r15 + 0x50]
    rax = v2054;

    // 0x142051008: mov rax, qword ptr [r15 + 0x88]
    rax = v2058;

    // 0x142051013: mov rax, qword ptr [r15 + 0xe8]
    rax = v2051;

    // 0x142051021: mov rax, qword ptr [r15 + 0xf8]
    rax = v2053;

    // 0x14205102f: mov rax, qword ptr [r15 + 0x100]
    rax = v2055;

    // 0x14205103d: mov rax, qword ptr [r15 + 0x120]
    rax = v2057;

    // 0x14205104b: mov rax, qword ptr [r15 + 0x158]
    rax = v2059;

    // 0x142051075: mov rax, qword ptr [r15 + 0x170]
    rax = v2049;

    // 0x1420510cd: imul r14, rax
    r14 = v3318;

    // 0x1420510d1: mov r9, rax
    r9 = v3848;

    // 0x1420510e5: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2797;

    // 0x1420510ef: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2973;

    // 0x1420510f6: mov rdx, r13
    rdx = v3891;

    // 0x1420510f9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x14205112d: mov r14, rdi
    r14 = v3895;

    // 0x14205113a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3240;

    // 0x142051149: add rsi, rdx
    rsi = v3952;

    // 0x14205114c: mov rax, qword ptr [rbp - 0x10]
    rax = v3174;

    // 0x142051161: mov r8, qword ptr [rbp - 0x48]
    r8 = v2911;

    // 0x142051165: mov rax, r8
    rax = v4011;

    // 0x142051188: add rcx, rdx
    rcx = v4048;

    // 0x1420511ea: mov rdx, r8
    rdx = v4011;

    // 0x142051204: add rcx, rsi
    rcx = v4191;

    // 0x14205122f: mov rdx, r8
    rdx = v4011;

    // 0x142051249: add rcx, rsi
    rcx = v4266;

    // 0x142051274: mov rdx, r8
    rdx = v4011;

    // 0x14205128e: add rcx, rsi
    rcx = v4341;

    // 0x1420512c4: mov r12, qword ptr [rbp - 0x30]
    r12 = v2822;

    // 0x1420512ce: mov r8, qword ptr [rbp - 0x38]
    r8 = v2809;

    // 0x1420512d2: imul r12, r8
    r12 = t11;

    // 0x1420512e3: add r11, r12
    r11 = t12;

    // 0x1420512e6: sub rcx, r11
    rcx = t13;

    // 0x1420512e9: add r11, r14
    r11 = t14;

    // 0x142051320: mov r15, qword ptr [rbp - 0x20]
    r15 = v3009;

    // 0x142051334: imul rdx, r9
    rdx = v4488;

    // 0x14205133b: imul r15, r8
    r15 = t15;

    // 0x14205133f: mov r14, r8
    r14 = v4420;

    // 0x142051342: mov r8, qword ptr [rbp - 0x70]
    r8 = v3636;

    // 0x142051346: sub r8, r15
    r8 = t16;

    // 0x142051349: sub r8, r13
    r8 = t17;

    // 0x14205134c: sub r8, rsi
    r8 = t18;

    // 0x14205134f: add r8, rdi
    r8 = t19;

    // 0x142051352: sub rdx, r15
    rdx = t20;

    // 0x142051358: add rsi, r15
    rsi = t21;

    // 0x14205135b: mov r15, qword ptr [rbp - 0x28]
    r15 = v2903;

    // 0x14205135f: imul r8, r15
    r8 = v4569;

    // 0x142051363: sub rdx, r8
    rdx = t22;

    // 0x142051366: add rsi, r8
    rsi = t23;

    // 0x14205136d: add rsi, rdx
    rsi = v4615;

    // 0x14205137a: mov rsi, qword ptr [rdx + rsi]
    rsi = t24;

    // 0x14205138c: add rdx, rcx
    rdx = t25;

    // 0x14205138f: sub rax, r12
    rax = t26;

    // 0x142051392: imul rdx, r15
    rdx = v4652;

    // 0x142051396: sub rax, rdx
    rax = t27;

    // 0x142051399: add r11, rdx
    r11 = t28;

    // 0x1420513a0: mov r12, r10
    r12 = v3971;

    // 0x1420513a3: add r11, rax
    r11 = v4680;

    // 0x1420513bd: mov rcx, rsi
    rcx = v4637;

    // 0x1420513c0: sub rcx, rax
    rcx = t29;

    // 0x1420513cd: add rdx, rcx
    rdx = t30;

    // 0x1420513dd: imul rdx, r15
    rdx = v4742;

    // 0x1420513e1: add rcx, rdx
    rcx = t31;

    // 0x1420513f5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3649;

    // 0x1420513f9: mov rsi, r9
    rsi = v4785;

    // 0x1420513fc: xor rsi, rdx
    rsi = t32;

    // 0x1420513ff: imul rsi, rdx
    rsi = t33;

    // 0x142051403: mov rcx, rsi
    rcx = v4796;

    // 0x142051406: shr rcx, 0x3c
    rcx = t34;

    // 0x14205140a: mov rax, rsi
    rax = v4796;

    // 0x14205140d: shr rax, 0x20
    rax = t35;

    // 0x142051411: shr rax, cl
    rax = t36;

    // 0x142051414: xor rax, rsi
    rax = t37;

    // 0x142051421: mov r8, r9
    r8 = v4785;

    // 0x142051424: xor r8, rdi
    r8 = t38;

    // 0x142051427: imul r8, rdi
    r8 = t39;

    // 0x14205142b: mov rcx, r8
    rcx = v4843;

    // 0x14205142e: shr rcx, 0x3c
    rcx = t40;

    // 0x142051432: mov rsi, r8
    rsi = v4843;

    // 0x142051435: shr rsi, 0x20
    rsi = t41;

    // 0x142051439: shr rsi, cl
    rsi = t42;

    // 0x14205143c: imul rax, rdx
    rax = t43;

    // 0x142051440: xor rsi, r8
    rsi = t44;

    // 0x142051443: imul rsi, rdi
    rsi = t45;

    // 0x142051447: xor rsi, rax
    rsi = t46;

    // 0x142051454: mov r8, r9
    r8 = v4785;

    // 0x142051457: mov r10, r9
    r10 = v4785;

    // 0x14205145a: xor r8, rdi
    r8 = t47;

    // 0x14205145d: imul r8, rdi
    r8 = t48;

    // 0x142051461: mov rcx, r8
    rcx = v4907;

    // 0x142051464: shr rcx, 0x3c
    rcx = t49;

    // 0x142051468: mov r9, r8
    r9 = v4907;

    // 0x14205146b: shr r9, 0x20
    r9 = t50;

    // 0x14205146f: shr r9, cl
    r9 = t51;

    // 0x14205147c: add rdx, rsi
    rdx = t52;

    // 0x14205147f: xor r9, r8
    r9 = t53;

    // 0x142051482: imul r9, rdi
    r9 = t54;

    // 0x142051486: xor r9, rax
    r9 = t55;

    // 0x142051493: xor rdi, r9
    rdi = t56;

    // 0x1420514a0: mov r8, r10
    r8 = v4898;

    // 0x1420514a3: xor r8, rsi
    r8 = t57;

    // 0x1420514a6: imul r8, rsi
    r8 = t58;

    // 0x1420514aa: mov rcx, r8
    rcx = v4984;

    // 0x1420514ad: shr rcx, 0x3c
    rcx = t59;

    // 0x1420514b1: mov r9, r8
    r9 = v4984;

    // 0x1420514b4: shr r9, 0x20
    r9 = t60;

    // 0x1420514b8: shr r9, cl
    r9 = t61;

    // 0x1420514bb: xor r9, r8
    r9 = t62;

    // 0x1420514be: imul r9, rsi
    r9 = t63;

    // 0x1420514c2: xor r9, rax
    r9 = t64;

    // 0x1420514cf: xor rcx, r9
    rcx = t65;

    // 0x1420514d4: or rcx, rdi
    rcx = t66;

    // 0x1420514d7: sete sil
    rsi = t67;

    // 0x1420514e5: mov r8, r10
    r8 = v4898;

    // 0x1420514e8: xor r8, rdi
    r8 = t68;

    // 0x1420514eb: imul r8, rdi
    r8 = t69;

    // 0x1420514ef: mov rcx, r8
    rcx = v5067;

    // 0x1420514f2: shr rcx, 0x3c
    rcx = t70;

    // 0x1420514f6: mov r9, r8
    r9 = v5067;

    // 0x1420514f9: shr r9, 0x20
    r9 = t71;

    // 0x1420514fd: shr r9, cl
    r9 = t72;

    // 0x142051500: xor r9, r8
    r9 = t73;

    // 0x142051503: imul r9, rdi
    r9 = t74;

    // 0x142051507: xor r9, rax
    r9 = t75;

    // 0x14205151c: sete al
    rax = t76;

    // 0x14205151f: and eax, esi
    rax = t77;

    // 0x142051525: imul rdx, rax
    rdx = t78;

    // 0x142051533: sub rax, rdx
    rax = t79;

    // 0x142051536: imul rax, r14
    rax = t80;

    // 0x14205153a: add rax, rdx
    rax = t81;

    // 0x142051547: mov r13, qword ptr [rbp - 0x50]
    r13 = v3662;

    // 0x14205154b: mov rsi, r13
    rsi = v5175;

    // 0x14205154e: xor rsi, rdx
    rsi = t82;

    // 0x142051551: imul rsi, rdx
    rsi = t83;

    // 0x142051555: mov rcx, rsi
    rcx = v5186;

    // 0x142051558: shr rcx, 0x3c
    rcx = t84;

    // 0x14205155c: mov rdi, rsi
    rdi = v5186;

    // 0x14205155f: shr rdi, 0x20
    rdi = t85;

    // 0x142051563: shr rdi, cl
    rdi = t86;

    // 0x142051570: mov r9, r13
    r9 = v5175;

    // 0x142051573: xor r9, r8
    r9 = t87;

    // 0x142051576: imul r9, r8
    r9 = t88;

    // 0x14205157a: mov rcx, r9
    rcx = v5226;

    // 0x14205157d: shr rcx, 0x3c
    rcx = t89;

    // 0x142051581: mov r10, r9
    r10 = v5226;

    // 0x142051584: shr r10, 0x20
    r10 = t90;

    // 0x142051588: shr r10, cl
    r10 = t91;

    // 0x14205158b: xor rdi, rsi
    rdi = t92;

    // 0x14205158e: imul rdi, rdx
    rdi = t93;

    // 0x142051592: xor r10, r9
    r10 = t94;

    // 0x142051595: imul r10, r8
    r10 = t95;

    // 0x142051599: xor r10, rdi
    r10 = t96;

    // 0x1420515a6: xor rdx, r10
    rdx = t97;

    // 0x1420515b3: mov r8, r13
    r8 = v5175;

    // 0x1420515b6: xor r8, rsi
    r8 = t98;

    // 0x1420515b9: imul r8, rsi
    r8 = t99;

    // 0x1420515bd: mov rcx, r8
    rcx = v5304;

    // 0x1420515c0: shr rcx, 0x3c
    rcx = t100;

    // 0x1420515c4: mov r9, r8
    r9 = v5304;

    // 0x1420515c7: shr r9, 0x20
    r9 = t101;

    // 0x1420515cb: shr r9, cl
    r9 = t102;

    // 0x1420515ce: xor r9, r8
    r9 = t103;

    // 0x1420515d1: imul r9, rsi
    r9 = t104;

    // 0x1420515d5: xor r9, rdi
    r9 = t105;

    // 0x1420515e2: xor r8, r9
    r8 = t106;

    // 0x1420515ef: mov r9, r13
    r9 = v5175;

    // 0x1420515f2: xor r9, rsi
    r9 = t107;

    // 0x1420515f5: imul r9, rsi
    r9 = t108;

    // 0x1420515f9: mov rcx, r9
    rcx = v5371;

    // 0x1420515fc: shr rcx, 0x3c
    rcx = t109;

    // 0x142051600: mov r10, r9
    r10 = v5371;

    // 0x142051603: shr r10, 0x20
    r10 = t110;

    // 0x142051607: shr r10, cl
    r10 = t111;

    // 0x14205160a: or r8, rdx
    r8 = t112;

    // 0x14205160d: xor r10, r9
    r10 = t113;

    // 0x142051610: imul r10, rsi
    r10 = t114;

    // 0x142051614: xor r10, rdi
    r10 = t115;

    // 0x142051621: xor rcx, r10
    rcx = t116;

    // 0x14205162e: mov r14, rbx
    r14 = v3882;

    // 0x142051642: sub rsi, rax
    rsi = t117;

    // 0x142051645: imul rsi, rdx
    rsi = v5471;

    // 0x14205164b: or rcx, r8
    rcx = t118;

    // 0x14205164e: sete dl
    rdx = t119;

    // 0x142051651: mov r10, rdx
    r10 = v5497;

    // 0x14205165e: mov r9, r13
    r9 = v5175;

    // 0x142051661: xor r9, rdx
    r9 = t120;

    // 0x142051664: imul r9, rdx
    r9 = t121;

    // 0x142051668: mov rcx, r9
    rcx = v5512;

    // 0x14205166b: shr rcx, 0x3c
    rcx = t122;

    // 0x14205166f: mov r8, r9
    r8 = v5512;

    // 0x142051672: shr r8, 0x20
    r8 = t123;

    // 0x142051676: shr r8, cl
    r8 = t124;

    // 0x142051679: and r10d, r15d
    r10 = t125;

    // 0x14205167c: mov r13, r10
    r13 = v5542;

    // 0x142051683: xor r8, r9
    r8 = t126;

    // 0x142051686: imul r8, rdx
    r8 = t127;

    // 0x14205168a: xor r8, rdi
    r8 = t128;

    // 0x14205168d: sub r8, rax
    r8 = t129;

    // 0x142051690: sub r8, rsi
    r8 = t130;

    // 0x14205169d: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3274;

    // 0x1420516a4: mov r10, r11
    r10 = v5598;

    // 0x1420516a7: xor r10, r9
    r10 = v5596;

    // 0x1420516ae: mov rcx, r10
    rcx = v5609;

    // 0x1420516b5: mov rdi, r10
    rdi = v5609;

    // 0x1420516bc: shr rdi, cl
    rdi = v5624;

    // 0x1420516c9: add rdx, r8
    rdx = t131;

    // 0x1420516dd: mov r9, r11
    r9 = v5598;

    // 0x1420516e0: mov rbx, r11
    rbx = v5598;

    // 0x1420516e3: xor r9, r8
    r9 = v5659;

    // 0x1420516ea: mov rcx, r9
    rcx = v5672;

    // 0x1420516f1: mov r10, r9
    r10 = v5672;

    // 0x14205171c: xor r11, r10
    r11 = v5728;

    // 0x142051723: mov rcx, r11
    rcx = v5737;

    // 0x14205172a: mov r9, r11
    r9 = v5737;

    // 0x142051748: mov r11, rbx
    r11 = v5663;

    // 0x14205174b: mov r15, rbx
    r15 = v5663;

    // 0x14205174e: xor r11, r10
    r11 = v5784;

    // 0x142051755: mov rcx, r11
    rcx = v5797;

    // 0x14205175c: mov rbx, r11
    rbx = v5797;

    // 0x14205178d: imul rdx, r13
    rdx = t132;

    // 0x142051794: mov r13, r14
    r13 = v5449;

    // 0x14205179a: lea r8, [rsi + rdx]
    r8 = t133;

    // 0x14205179e: add r8, rax
    r8 = t134;

    // 0x1420517ab: sub r9, r8
    r9 = t135;

    // 0x1420517cc: mov r11, r15
    r11 = v5788;

    // 0x1420517cf: xor r11, r10
    r11 = v5937;

    // 0x1420517d6: mov rcx, r11
    rcx = v5948;

    // 0x1420517dd: mov r14, r11
    r14 = v5948;

    // 0x1420517e4: shr r14, cl
    r14 = v5963;

    // 0x1420517f8: mov rdi, r14
    rdi = v5988;

    // 0x1420517fb: sub rdi, rax
    rdi = t136;

    // 0x1420517fe: sub rdi, rsi
    rdi = t137;

    // 0x142051801: sub rdi, rdx
    rdi = t138;

    // 0x142051804: sub rdi, r9
    rdi = v6024;

    // 0x142051811: mov r11, r15
    r11 = v5788;

    // 0x142051814: xor r11, r10
    r11 = v6040;

    // 0x14205181b: mov rcx, r11
    rcx = v6051;

    // 0x142051822: mov r14, r11
    r14 = v6051;

    // 0x142051836: add rcx, rdi
    rcx = t139;

    // 0x14205184b: mov rdi, r14
    rdi = v6101;

    // 0x14205184e: sub rdi, rax
    rdi = t140;

    // 0x142051851: sub rdi, rsi
    rdi = t141;

    // 0x142051854: sub rdi, rdx
    rdi = t142;

    // 0x142051862: sub rdi, r9
    rdi = v6137;

    // 0x142051865: sub rdi, rcx
    rdi = v6167;

    // 0x142051872: add rax, rdi
    rax = t143;

    // 0x142051875: add r8, qword ptr [rbp - 0xd0]
    r8 = t144;

    // 0x14205187c: add r8, r9
    r8 = v6193;

    // 0x14205187f: add r8, rcx
    r8 = v6201;

    // 0x14205188c: add rcx, r8
    rcx = t145;

    // 0x14205188f: mov rdx, rcx
    rdx = v6219;

    // 0x142051892: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3848;

    // 0x1420518a6: mov r14, qword ptr [rbp - 0x68]
    r14 = v3796;

    // 0x1420518b1: add rdx, rax
    rdx = v6227;

    // 0x1420518c5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3610;

    // 0x1420518c9: imul r15, rcx
    r15 = t146;

    // 0x1420518cd: sub rcx, r14
    rcx = v6300;

    // 0x1420518d0: mov rax, rcx
    rax = v6306;

    // 0x1420518d3: imul rax, qword ptr [rbp - 0x30]
    rax = t147;

    // 0x1420518d8: add r14, rax
    r14 = v6316;

    // 0x1420518db: sub r15, r14
    r15 = t148;

    // 0x1420518de: imul r15, qword ptr [rbp - 0x38]
    r15 = t149;

    // 0x1420518e3: add rax, r15
    rax = t150;

    // 0x1420518e6: sub rcx, rax
    rcx = t151;

    // 0x1420518e9: mov r9, qword ptr [rbp - 0x60]
    r9 = v3649;

    // 0x1420518ed: sub r9, r14
    r9 = t152;

    // 0x1420518f0: sub r9, r15
    r9 = t153;

    // 0x1420518f3: imul r9, qword ptr [rbp - 0x20]
    r9 = v6366;

    // 0x1420518f8: lea rax, [r14 + r15]
    rax = t154;

    // 0x1420518fc: add rax, r9
    rax = t155;

    // 0x1420518ff: sub rcx, r9
    rcx = t156;

    // 0x142051906: imul rcx, qword ptr [rbp - 0x28]
    rcx = t157;

    // 0x142051912: add rax, rcx
    rax = t158;

    // 0x142051919: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3662;

    // 0x14205191d: mov eax, edx
    rax = t159;

    // 0x14205191f: and eax, 0x1d110c2
    rax = t160;

    // 0x142051924: add eax, eax
    rax = t161;

    // 0x142051926: mov edi, edx
    rdi = t162;

    // 0x142051928: sub edi, eax
    rdi = t163;

    // 0x14205192f: add edi, ecx
    rdi = t164;

    // 0x142051936: and edi, esi
    rdi = t165;

    // 0x142051938: mov r13, rdi
    r13 = v6489;

    // 0x14205193b: mov rdi, rdx
    rdi = v6441;

    // 0x14205193e: shr rdi, 0x1c
    rdi = t166;

    // 0x142051942: mov rsi, rdx
    rsi = v6441;

    // 0x142051945: shr rsi, 0x1b
    rsi = t167;

    // 0x142051949: and esi, 0x40ac377
    rsi = t168;

    // 0x142051956: lea r12d, [rdx + rcx]
    r12 = t169;

    // 0x14205195a: mov r10, rdx
    r10 = v6441;

    // 0x142051962: and r12d, edx
    r12 = t170;

    // 0x14205196b: setb r11b
    r11 = t171;

    // 0x14205196f: mov r8, rdi
    r8 = v6500;

    // 0x142051972: add r8d, r11d
    r8 = t172;

    // 0x14205197c: sub r8d, esi
    r8 = t173;

    // 0x14205197f: neg eax
    rax = t174;

    // 0x142051981: add eax, r10d
    rax = t175;

    // 0x142051984: add eax, 0x9d110c1
    rax = t176;

    // 0x142051989: and eax, edx
    rax = t177;

    // 0x142051994: setne dil
    rdi = t178;

    // 0x1420519a4: seta dl
    rdx = t179;

    // 0x1420519ad: seta r10b
    r10 = t180;

    // 0x1420519b1: lea eax, [rdi + r8]
    rax = t181;

    // 0x1420519b5: sub r8d, r10d
    r8 = t182;

    // 0x1420519bd: add r8d, ecx
    r8 = t183;

    // 0x1420519c0: mov ecx, r8d
    rcx = t183;

    // 0x1420519c3: and ecx, ebx
    rcx = t184;

    // 0x1420519d0: mov r12d, r8d
    r12 = t183;

    // 0x1420519d3: or r12d, ecx
    r12 = t185;

    // 0x1420519d6: sub eax, r10d
    rax = t186;

    // 0x1420519d9: mov ecx, eax
    rcx = t186;

    // 0x1420519db: and ecx, ebx
    rcx = t187;

    // 0x1420519dd: add eax, 0xa0563ba
    rax = t188;

    // 0x1420519e2: mov esi, eax
    rsi = t188;

    // 0x1420519e4: and esi, ebx
    rsi = t189;

    // 0x1420519e6: sub eax, edx
    rax = t190;

    // 0x1420519e8: sub eax, r12d
    rax = t191;

    // 0x1420519eb: mov ebx, eax
    rbx = t191;

    // 0x1420519f3: and ebx, r13d
    rbx = t192;

    // 0x1420519f6: shl rax, 0x1c
    rax = t193;

    // 0x1420519fa: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6496;

    // 0x142051a01: or rax, r13
    rax = t194;

    // 0x142051a0a: sete cl
    rcx = t195;

    // 0x142051a0d: and dil, cl
    rdi = t196;

    // 0x142051a17: setb cl
    rcx = t197;

    // 0x142051a1a: or cl, dil
    rcx = t198;

    // 0x142051a1d: add r12d, edx
    r12 = t199;

    // 0x142051a20: neg r12d
    r12 = t200;

    // 0x142051a2a: sete dil
    rdi = t201;

    // 0x142051a2e: and dl, dil
    rdx = t202;

    // 0x142051a33: seta bl
    rbx = t203;

    // 0x142051a36: or bl, dl
    rbx = t204;

    // 0x142051a42: and rax, rdx
    rax = t205;

    // 0x142051a45: sub rax, r14
    rax = t206;

    // 0x142051a48: sub cl, bl
    rcx = t207;

    // 0x142051a4a: movzx ecx, cl
    rcx = t208;

    // 0x142051a4d: shl rcx, 0x38
    rcx = t209;

    // 0x142051a51: add rax, rcx
    rax = t210;

    // 0x142051a54: sub rax, r15
    rax = t211;

    // 0x142051a57: sub rax, r9
    rax = t212;

    // 0x142051a5a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6407;

    // 0x142051a61: sub rax, rdx
    rax = t213;

    // 0x142051a64: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6388;

    // 0x142051a68: sub rcx, rdx
    rcx = t214;

    // 0x142051a70: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6422;

    // 0x142051a74: add rdx, rax
    rdx = v7004;

    // 0x142051a77: sub rcx, rax
    rcx = v6992;

    // 0x142051a7a: mov rax, qword ptr [rbp - 0x18]
    rax = v6231;

    // 0x142051a7e: or rax, qword ptr [rbp - 0x58]
    rax = v6145;

    // 0x142051a8a: add rcx, rdx
    rcx = v7006;

    // 0x142051a9b: mov r14, qword ptr [rbp - 0x120]
    r14 = v3623;

    // 0x142051aa2: imul rax, r14
    rax = t215;

    // 0x142051aa6: mov r12, qword ptr [rbp - 0x118]
    r12 = v3714;

    // 0x142051aad: sub r14, r12
    r14 = t216;

    // 0x142051ab0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5129;

    // 0x142051ab4: imul rcx, r14
    rcx = t217;

    // 0x142051ab8: add r12, rcx
    r12 = t218;

    // 0x142051abb: sub rax, r12
    rax = t219;

    // 0x142051abe: imul rax, qword ptr [rbp - 0x38]
    rax = t220;

    // 0x142051ac3: add r12, rax
    r12 = t221;

    // 0x142051ac6: add rax, rcx
    rax = t222;

    // 0x142051ac9: sub r14, rax
    r14 = t223;

    // 0x142051acc: shl r8, 0x1c
    r8 = t224;

    // 0x142051ad0: or r8, r13
    r8 = t225;

    // 0x142051ad3: mov r15, qword ptr [rbp - 0xe8]
    r15 = v6570;

    // 0x142051adf: lea ebx, [r15 + rax]
    rbx = t226;

    // 0x142051ae8: and ebx, eax
    rbx = t227;

    // 0x142051aea: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3701;

    // 0x142051af1: sub rdx, r12
    rdx = t228;

    // 0x142051af4: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7166;

    // 0x142051af9: sub r14, rdx
    r14 = t229;

    // 0x142051afc: mov rdi, r14
    rdi = v7178;

    // 0x142051aff: imul rdi, qword ptr [rbp - 0x28]
    rdi = t230;

    // 0x142051b04: lea rax, [r12 + rdx]
    rax = t231;

    // 0x142051b08: add rax, rdi
    rax = t232;

    // 0x142051b0b: neg r12
    r12 = t233;

    // 0x142051b0e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2797;

    // 0x142051b1b: mov r9, qword ptr [rbp - 0x50]
    r9 = v3662;

    // 0x142051b1f: mov rsi, r9
    rsi = v7227;

    // 0x142051b22: shr rsi, 0x38
    rsi = t234;

    // 0x142051b26: shr r9, 0x37
    r9 = t235;

    // 0x142051b2a: and r9b, 0x23
    r9 = t236;

    // 0x142051b2e: mov r13, r9
    r13 = v7245;

    // 0x142051b3a: setb r9b
    r9 = t237;

    // 0x142051b45: sete r15b
    r15 = t238;

    // 0x142051b49: and r11b, r15b
    r11 = t239;

    // 0x142051b4c: or r11b, r9b
    r11 = t240;

    // 0x142051b55: seta bl
    rbx = t241;

    // 0x142051b58: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6517;

    // 0x142051b5f: add r9d, r10d
    r9 = t242;

    // 0x142051b62: neg r9d
    r9 = t243;

    // 0x142051b6c: sete r9b
    r9 = t244;

    // 0x142051b70: and r10b, r9b
    r10 = t245;

    // 0x142051b73: or r10b, bl
    r10 = t246;

    // 0x142051b76: add r10b, r13b
    r10 = t247;

    // 0x142051b79: add r11b, sil
    r11 = t248;

    // 0x142051b7c: sub r11b, r10b
    r11 = t249;

    // 0x142051b89: and r8, rsi
    r8 = t250;

    // 0x142051b8c: add r11b, 0x91
    r11 = t251;

    // 0x142051b90: movzx esi, r11b
    rsi = t252;

    // 0x142051b94: shl rsi, 0x38
    rsi = t253;

    // 0x142051b98: or r8, rsi
    r8 = t254;

    // 0x142051b9b: shr r8, cl
    r8 = t255;

    // 0x142051b9e: mov rcx, r12
    rcx = v7202;

    // 0x142051ba1: sub rcx, rdx
    rcx = t256;

    // 0x142051ba4: sub rcx, rdi
    rcx = t257;

    // 0x142051ba7: add rcx, r8
    rcx = t258;

    // 0x142051baa: sub r14, rdi
    r14 = t259;

    // 0x142051bad: mov r15, qword ptr [rbp - 0x48]
    r15 = v5904;

    // 0x142051bb5: add rax, rcx
    rax = v7194;

    // 0x142051bb8: sub r14, rcx
    r14 = v7434;

    // 0x142051bbb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7024;

    // 0x142051bc3: add r14, rax
    r14 = v7448;

    // 0x142051bd4: mov r9, qword ptr [rbp - 0x70]
    r9 = v3636;

    // 0x142051bdc: mov r8, qword ptr [rbp - 0x38]
    r8 = v2809;

    // 0x142051be0: mov edx, r8d
    rdx = t2;

    // 0x142051be3: xor dl, 1
    rdx = t260;

    // 0x142051be6: movzx edx, dl
    rdx = t261;

    // 0x142051be9: or rdx, r15
    rdx = v7501;

    // 0x142051bec: mov r11, qword ptr [rbp - 0x20]
    r11 = v5451;

    // 0x142051bf0: or rdx, r11
    rdx = t262;

    // 0x142051bf3: mov r10, qword ptr [rbp - 0x28]
    r10 = v5542;

    // 0x142051bf7: or rdx, r10
    rdx = t263;

    // 0x142051bfa: or rdx, qword ptr [rbp - 0x58]
    rdx = v7521;

    // 0x142051bfe: imul rdx, r9
    rdx = t264;

    // 0x142051c10: imul rdi, rdx
    rdi = t265;

    // 0x142051c14: add rdi, rcx
    rdi = t266;

    // 0x142051c1b: imul rdx, rax
    rdx = t267;

    // 0x142051c1f: add rdx, r9
    rdx = t268;

    // 0x142051c22: add rdx, qword ptr [rbp - 0x78]
    rdx = t269;

    // 0x142051c2b: add rdx, rdi
    rdx = v7547;

    // 0x142051c2e: mov rax, qword ptr [rbp - 0x80]
    rax = v3781;

    // 0x142051c32: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3649;

    // 0x142051c36: sub rcx, rax
    rcx = v7593;

    // 0x142051c39: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5129;

    // 0x142051c3d: or rdi, r8
    rdi = t270;

    // 0x142051c44: or rdi, r11
    rdi = t271;

    // 0x142051c47: or rdi, rbx
    rdi = v7623;

    // 0x142051c4a: or r15, r10
    r15 = v7519;

    // 0x142051c51: or rdi, r15
    rdi = t272;

    // 0x142051c54: imul rdi, rcx
    rdi = t273;

    // 0x142051c58: add rdi, rax
    rdi = v7662;

    // 0x142051c5b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3796;

    // 0x142051c61: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3688;

    // 0x142051c68: or eax, r9d
    rax = t274;

    // 0x142051c6b: lea esi, [rcx + r9]
    rsi = t275;

    // 0x142051c6f: mov r10, rcx
    r10 = v7674;

    // 0x142051c72: mov ecx, esi
    rcx = t275;

    // 0x142051c7c: mov eax, r9d
    rax = t276;

    // 0x142051c7f: and eax, r11d
    rax = t277;

    // 0x142051c82: and ecx, r11d
    rcx = t278;

    // 0x142051c88: mov r8, r9
    r8 = v7678;

    // 0x142051c8b: mov r12, r9
    r12 = v7678;

    // 0x142051c8e: shr r8, 0x1f
    r8 = t279;

    // 0x142051c92: mov r13d, r8d
    r13 = t280;

    // 0x142051c95: and r13d, r11d
    r13 = t281;

    // 0x142051c98: mov r9, r10
    r9 = v7691;

    // 0x142051c9f: lea r15d, [r9 + r8]
    r15 = t282;

    // 0x142051ca3: or r8d, r9d
    r8 = t283;

    // 0x142051cb2: seta r10b
    r10 = t284;

    // 0x142051cb6: add r15d, ebx
    r15 = t282;

    // 0x142051cb9: mov eax, r15d
    rax = t282;

    // 0x142051cbc: and eax, r11d
    rax = t285;

    // 0x142051cc2: sub r15d, r10d
    r15 = t286;

    // 0x142051cc5: and r11d, r15d
    r11 = t287;

    // 0x142051cc8: shl r15, 0x1f
    r15 = t288;

    // 0x142051ccc: or rsi, r15
    rsi = v7850;

    // 0x142051ccf: mov rcx, r12
    rcx = v7733;

    // 0x142051cd2: shr rcx, 0x3e
    rcx = t289;

    // 0x142051cd6: mov r15, qword ptr [rbp - 0x68]
    r15 = v3796;

    // 0x142051ce5: or r12b, cl
    r12 = t290;

    // 0x142051cfd: mov r13, qword ptr [rbp - 0x110]
    r13 = v4694;

    // 0x142051d04: mov r15, qword ptr [rbp - 0x108]
    r15 = v4764;

    // 0x142051d26: mov r12, qword ptr [rbp - 0x128]
    r12 = v3253;

    // 0x142051d2d: mov rax, qword ptr [rbp - 0xa0]
    rax = v6279;

    // 0x142051d38: mov rax, qword ptr [rbp - 0x40]
    rax = v7046;

    // 0x142051d50: seta al
    rax = t291;

    // 0x142051d53: add r8d, r10d
    r8 = t292;

    // 0x142051d56: neg r8d
    r8 = t293;

    // 0x142051d60: sete dl
    rdx = t294;

    // 0x142051d63: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7875;

    // 0x142051d67: add dil, cl
    rdi = t290;

    // 0x142051d6a: add dil, bl
    rdi = t290;

    // 0x142051d6d: and r10b, dl
    r10 = t295;

    // 0x142051d70: or r10b, al
    r10 = t296;

    // 0x142051d73: add r10b, byte ptr [rbp - 0x70]
    r10 = t297;

    // 0x142051d77: sub dil, r10b
    rdi = t298;

    // 0x142051d84: and rax, rsi
    rax = t299;

    // 0x142051d87: movzx ecx, dil
    rcx = t300;

    // 0x142051d8b: shl rcx, 0x3e
    rcx = t301;

    // 0x142051d8f: or rax, rcx
    rax = t302;

    // 0x142051d92: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3675;

    // 0x142051d99: sub rsi, rax
    rsi = t303;

    // 0x142051d9c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7605;

    // 0x142051da0: imul rdi, rsi
    rdi = t304;

    // 0x142051dae: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2797;

    // 0x142051db8: sub rcx, rax
    rcx = t305;

    // 0x142051dbb: sub rcx, rdi
    rcx = t306;

    // 0x142051dc8: add rdx, rcx
    rdx = t307;

    // 0x142051dcb: add rax, rdi
    rax = t308;

    // 0x142051dce: mov rcx, rsi
    rcx = v8141;

    // 0x142051dd1: sub rcx, rdi
    rcx = t309;

    // 0x142051dd4: mov r9, qword ptr [rbp - 0x20]
    r9 = v5451;

    // 0x142051dd8: imul rdx, r9
    rdx = v8184;

    // 0x142051ddc: add rax, rdx
    rax = t310;

    // 0x142051ddf: sub rcx, rdx
    rcx = t311;

    // 0x142051de2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7024;

    // 0x142051de6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7637;

    // 0x142051dea: or rdx, rsi
    rdx = v8234;

    // 0x142051ded: imul rcx, rdx
    rcx = t312;

    // 0x142051df1: mov rdi, rdx
    rdi = v8236;

    // 0x142051df4: add rcx, rax
    rcx = t313;

    // 0x142051dff: mov rax, qword ptr [rbp - 0x38]
    rax = v2809;

    // 0x142051e03: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3274;

    // 0x142051e2a: add rcx, r15
    rcx = v8270;

    // 0x142051e2d: mov rax, qword ptr [rbp - 0x130]
    rax = v3952;

    // 0x142051e34: sub rax, r15
    rax = v8296;

    // 0x142051e37: add rax, rdx
    rax = v8298;

    // 0x142051e3a: imul rax, r9
    rax = v8306;

    // 0x142051e3e: add rcx, rax
    rcx = v8314;

    // 0x142051e44: imul rdx, rdi
    rdx = t314;

    // 0x142051e48: add rdx, rcx
    rdx = t315;

    // 0x142051e60: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3688;

    // 0x142051e67: sub rax, r9
    rax = t316;

    // 0x142051e74: add rcx, rax
    rcx = t317;

    // 0x142051e77: mov r14, qword ptr [rbp - 0x18]
    r14 = v6231;

    // 0x142051e7f: add rcx, r9
    rcx = v8366;

    // 0x142051e93: or rdx, qword ptr [rbp - 0x178]
    rdx = v3210;

    // 0x142051e9a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3701;

    // 0x142051ea1: sub rcx, r15
    rcx = v8429;

    // 0x142051ea4: or rdx, rsi
    rdx = v8422;

    // 0x142051ea7: imul rdx, rcx
    rdx = v8431;

    // 0x142051eab: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3727;

    // 0x142051eb2: sub r9, rcx
    r9 = t318;

    // 0x142051eb9: add r9, rcx
    r9 = v8450;

    // 0x142051ebc: add rdx, r15
    rdx = v8446;

    // 0x142051ebf: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3753;

    // 0x142051ed7: mov r10, qword ptr [rbp - 0x168]
    r10 = v3740;

    // 0x142051f08: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3240;

    // 0x142051f20: or rdi, rdx
    rdi = v8544;

    // 0x142051f23: or rdi, rsi
    rdi = v8553;

    // 0x142051f26: mov r8, qword ptr [rbp - 0x28]
    r8 = v5542;

    // 0x142051f2a: mov rax, r8
    rax = v8590;

    // 0x142051f2d: mov r13, qword ptr [rbp - 0x58]
    r13 = v6145;

    // 0x142051f31: or rax, r13
    rax = v8592;

    // 0x142051f34: or rax, rdi
    rax = v8596;

    // 0x142051f3e: add rdx, r10
    rdx = v8610;

    // 0x142051f41: add rax, qword ptr [rbp - 0x148]
    rax = v4093;

    // 0x142051f7e: mov rax, qword ptr [rbp - 0x170]
    rax = v3766;

    // 0x142051f85: imul rcx, rax
    rcx = t319;

    // 0x142051f89: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4637;

    // 0x142051f8d: sub rax, rdi
    rax = t320;

    // 0x142051f90: mov rsi, rax
    rsi = v8695;

    // 0x142051f93: mov r10, qword ptr [rbp - 0x30]
    r10 = v5129;

    // 0x142051f97: imul rsi, r10
    rsi = t321;

    // 0x142051f9b: add rdi, rsi
    rdi = t322;

    // 0x142051f9e: sub rcx, rdi
    rcx = t323;

    // 0x142051fa1: mov r11, qword ptr [rbp - 0x38]
    r11 = v2809;

    // 0x142051fa5: imul rcx, r11
    rcx = t324;

    // 0x142051fa9: sub rdx, rdi
    rdx = t325;

    // 0x142051fac: mov r9, rdi
    r9 = v8711;

    // 0x142051faf: sub rdx, rcx
    rdx = t326;

    // 0x142051fbc: add rdi, rdx
    rdi = t327;

    // 0x142051fbf: add rsi, rcx
    rsi = t328;

    // 0x142051fc2: sub rax, rsi
    rax = t329;

    // 0x142051fc5: mov rsi, r15
    rsi = v8270;

    // 0x142051fc8: sub rsi, r9
    rsi = t330;

    // 0x142051fcb: lea rdx, [r9 + rcx]
    rdx = t331;

    // 0x142051fcf: sub rsi, rcx
    rsi = t332;

    // 0x142051fd2: mov r15, qword ptr [rbp - 0x20]
    r15 = v5451;

    // 0x142051fd6: imul rdi, r15
    rdi = v8753;

    // 0x142051fda: add rdx, rdi
    rdx = t333;

    // 0x142051fdd: sub rax, rdi
    rax = t334;

    // 0x142051fe0: sub rsi, rdi
    rsi = t335;

    // 0x142051fe3: mov rcx, rax
    rcx = v8811;

    // 0x142051fe6: imul rcx, r8
    rcx = t336;

    // 0x142051fea: add rdx, rcx
    rdx = t337;

    // 0x142051fed: sub rsi, rcx
    rsi = t338;

    // 0x142051ff0: sub rax, rcx
    rax = t339;

    // 0x142051ff3: mov r9, qword ptr [rbp - 0x48]
    r9 = v5904;

    // 0x142051ffb: add rdx, rsi
    rdx = v8833;

    // 0x142051ffe: sub rax, rsi
    rax = v8849;

    // 0x142052006: add rax, rdx
    rax = v8863;

    // 0x142052026: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6101;

    // 0x14205202d: sub rdx, rax
    rdx = v8916;

    // 0x14205203d: add rax, qword ptr [rbp - 0xd0]
    rax = v3597;

    // 0x142052055: add rdx, rcx
    rdx = v8946;

    // 0x14205206a: imul rax, r10
    rax = t340;

    // 0x142052078: imul rdx, r10
    rdx = t341;

    // 0x142052086: add rcx, rdx
    rcx = t342;

    // 0x142052089: imul rcx, r11
    rcx = t343;

    // 0x14205208d: sub rdx, rcx
    rdx = t344;

    // 0x14205209a: add rsi, rdx
    rsi = t345;

    // 0x14205209d: imul rsi, r15
    rsi = v9013;

    // 0x1420520a1: sub rdx, rsi
    rdx = t346;

    // 0x1420520ae: add rdi, rdx
    rdi = t347;

    // 0x1420520b1: imul rdi, r8
    rdi = t348;

    // 0x1420520b5: sub rdx, rdi
    rdx = t349;

    // 0x1420520c2: add r8, rdx
    r8 = t350;

    // 0x1420520c9: sub rdx, r8
    rdx = v9047;

    // 0x1420520d6: add r9, rdx
    r9 = t351;

    // 0x1420520dd: sub rdx, r9
    rdx = v9069;

    // 0x1420520ea: add r10, rdx
    r10 = t352;

    // 0x1420520f1: add rax, qword ptr [rbp - 0xc0]
    rax = t353;

    // 0x1420520f8: add rax, rcx
    rax = t354;

    // 0x1420520fb: add rax, rsi
    rax = t355;

    // 0x1420520fe: add rax, rdi
    rax = t356;

    // 0x142052101: add rax, r8
    rax = v9137;

    // 0x142052104: add rax, r9
    rax = v9145;

    // 0x142052107: add rax, r10
    rax = v9153;

    // 0x142052114: add rcx, rax
    rcx = t357;

    // 0x142052117: add rcx, qword ptr [rbp - 0xa0]
    rcx = t358;

    // 0x142052125: pop rbp
    rbp = v2057;

    // 0x1403f5735: mov rsp, r12
    rsp = v7974;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7989;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7470;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7583;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7666;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8249;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8338;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8392;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8472;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8464;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8883;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f5745: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t366;
    *(uint8_t*)0x7fff001fee76 = t367;
    *(uint8_t*)0x7fff001fee75 = t368;
    *(uint8_t*)0x7fff001fee74 = t369;
    *(uint8_t*)0x7fff001fee73 = t370;
    *(uint8_t*)0x7fff001fee72 = t371;
    *(uint8_t*)0x7fff001fee71 = t372;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t373;
    *(uint8_t*)0x7fff001fee96 = t374;
    *(uint8_t*)0x7fff001fee95 = t375;
    *(uint8_t*)0x7fff001fee94 = t376;
    *(uint8_t*)0x7fff001fee93 = t377;
    *(uint8_t*)0x7fff001fee92 = t378;
    *(uint8_t*)0x7fff001fee91 = t379;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t380;
    *(uint8_t*)0x7fff001feece = t381;
    *(uint8_t*)0x7fff001feecd = t382;
    *(uint8_t*)0x7fff001feecc = t383;
    *(uint8_t*)0x7fff001feecb = t384;
    *(uint8_t*)0x7fff001feeca = t385;
    *(uint8_t*)0x7fff001feec9 = t386;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t394;
    *(uint8_t*)0x7fff001fef2e = t395;
    *(uint8_t*)0x7fff001fef2d = t396;
    *(uint8_t*)0x7fff001fef2c = t397;
    *(uint8_t*)0x7fff001fef2b = t398;
    *(uint8_t*)0x7fff001fef2a = t399;
    *(uint8_t*)0x7fff001fef29 = t400;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t401;
    *(uint8_t*)0x7fff001fef3e = t402;
    *(uint8_t*)0x7fff001fef3d = t403;
    *(uint8_t*)0x7fff001fef3c = t404;
    *(uint8_t*)0x7fff001fef3b = t405;
    *(uint8_t*)0x7fff001fef3a = t406;
    *(uint8_t*)0x7fff001fef39 = t407;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t408;
    *(uint8_t*)0x7fff001fef46 = t409;
    *(uint8_t*)0x7fff001fef45 = t410;
    *(uint8_t*)0x7fff001fef44 = t411;
    *(uint8_t*)0x7fff001fef43 = t412;
    *(uint8_t*)0x7fff001fef42 = t413;
    *(uint8_t*)0x7fff001fef41 = t414;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t422;
    *(uint8_t*)0x7fff001fef96 = t423;
    *(uint8_t*)0x7fff001fef95 = t424;
    *(uint8_t*)0x7fff001fef94 = t425;
    *(uint8_t*)0x7fff001fef93 = t426;
    *(uint8_t*)0x7fff001fef92 = t427;
    *(uint8_t*)0x7fff001fef91 = t428;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ce9ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14297859e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429785af: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142050d3e: push rbp
    *(uint8_t*)0x7fff001fee37 = t415;
    *(uint8_t*)0x7fff001fee36 = t416;
    *(uint8_t*)0x7fff001fee35 = t417;
    *(uint8_t*)0x7fff001fee34 = t418;
    *(uint8_t*)0x7fff001fee33 = t419;
    *(uint8_t*)0x7fff001fee32 = t420;
    *(uint8_t*)0x7fff001fee31 = t421;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142050d51: mov edx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t443;

    // 0x142050d6e: shr edx, 0x1f
    *(bytes<0>*)<sym> = t444;

    // 0x142050d95: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x142050da0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t445;
    *(uint8_t*)0x7fff001fedfe = t446;
    *(uint8_t*)0x7fff001fedfd = t447;
    *(uint8_t*)0x7fff001fedfc = t448;
    *(uint8_t*)0x7fff001fedfb = t449;
    *(uint8_t*)0x7fff001fedfa = t450;
    *(uint8_t*)0x7fff001fedf9 = t451;
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x142050dae: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x9fe0ee159e7813d;

    // 0x142050db1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142050dc1: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x9fe0ee159e7813e;

    // 0x142050dd8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2911;

    // 0x142050de5: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x142050df4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2973;

    // 0x142050e15: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x142050e3c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2903;

    // 0x142050e4a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3113;

    // 0x142050e58: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x8e;
    *(uint8_t*)0x7fff001fedae = 0xe3;
    *(uint8_t*)0x7fff001fedad = 0xe1;
    *(uint8_t*)0x7fff001fedac = 0x34;
    *(uint8_t*)0x7fff001fedab = 0x76;
    *(uint8_t*)0x7fff001fedaa = 0xc4;
    *(uint8_t*)0x7fff001feda9 = 0xb1;
    *(uint64_t*)0x7fff001feda8 = v2797;

    // 0x142050e79: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3174;

    // 0x142050e89: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf239fbc02d34b05b;

    // 0x142050e8f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3210;

    // 0x142050ea2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf239fbc02d34b05c;

    // 0x142050ea8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3240;

    // 0x142050f4e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3274;

    // 0x142050f7a: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3333;

    // 0x142050f95: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x142050fd1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142050fd4: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v3253;

    // 0x142050fde: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xe3;
    *(uint8_t*)0x7fff001fed66 = 0x2b;
    *(uint8_t*)0x7fff001fed65 = 0x74;
    *(uint8_t*)0x7fff001fed64 = 0x16;
    *(uint8_t*)0x7fff001fed63 = 0xfe;
    *(uint8_t*)0x7fff001fed62 = 0x5f;
    *(uint8_t*)0x7fff001fed61 = 0xa9;
    *(uint64_t*)0x7fff001fed60 = v3597;

    // 0x142050fe9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t452;
    *(uint8_t*)0x7fff001fedf6 = t453;
    *(uint8_t*)0x7fff001fedf5 = t454;
    *(uint8_t*)0x7fff001fedf4 = t455;
    *(uint8_t*)0x7fff001fedf3 = t456;
    *(uint8_t*)0x7fff001fedf2 = t457;
    *(uint8_t*)0x7fff001fedf1 = t458;
    *(uint64_t*)0x7fff001fedf0 = v3610;

    // 0x142050ff1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t459;
    *(uint8_t*)0x7fff001fed16 = t460;
    *(uint8_t*)0x7fff001fed15 = t461;
    *(uint8_t*)0x7fff001fed14 = t462;
    *(uint8_t*)0x7fff001fed13 = t463;
    *(uint8_t*)0x7fff001fed12 = t464;
    *(uint8_t*)0x7fff001fed11 = t465;
    *(uint64_t*)0x7fff001fed10 = v3623;

    // 0x142050ffc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v3636;

    // 0x142051004: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t466;
    *(uint8_t*)0x7fff001fedd6 = t467;
    *(uint8_t*)0x7fff001fedd5 = t468;
    *(uint8_t*)0x7fff001fedd4 = t469;
    *(uint8_t*)0x7fff001fedd3 = t470;
    *(uint8_t*)0x7fff001fedd2 = t471;
    *(uint8_t*)0x7fff001fedd1 = t472;
    *(uint64_t*)0x7fff001fedd0 = v3649;

    // 0x14205100f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t473;
    *(uint8_t*)0x7fff001fede6 = t474;
    *(uint8_t*)0x7fff001fede5 = t475;
    *(uint8_t*)0x7fff001fede4 = t476;
    *(uint8_t*)0x7fff001fede3 = t477;
    *(uint8_t*)0x7fff001fede2 = t478;
    *(uint8_t*)0x7fff001fede1 = t479;
    *(uint64_t*)0x7fff001fede0 = v3662;

    // 0x14205101a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t480;
    *(uint8_t*)0x7fff001fecfe = t481;
    *(uint8_t*)0x7fff001fecfd = t482;
    *(uint8_t*)0x7fff001fecfc = t483;
    *(uint8_t*)0x7fff001fecfb = t484;
    *(uint8_t*)0x7fff001fecfa = t485;
    *(uint8_t*)0x7fff001fecf9 = t486;
    *(uint64_t*)0x7fff001fecf8 = v3675;

    // 0x142051028: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t487;
    *(uint8_t*)0x7fff001fed7e = t488;
    *(uint8_t*)0x7fff001fed7d = t489;
    *(uint8_t*)0x7fff001fed7c = t490;
    *(uint8_t*)0x7fff001fed7b = t491;
    *(uint8_t*)0x7fff001fed7a = t492;
    *(uint8_t*)0x7fff001fed79 = t493;
    *(uint64_t*)0x7fff001fed78 = v3688;

    // 0x142051036: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t494;
    *(uint8_t*)0x7fff001fed6e = t495;
    *(uint8_t*)0x7fff001fed6d = t496;
    *(uint8_t*)0x7fff001fed6c = t497;
    *(uint8_t*)0x7fff001fed6b = t498;
    *(uint8_t*)0x7fff001fed6a = t499;
    *(uint8_t*)0x7fff001fed69 = t500;
    *(uint64_t*)0x7fff001fed68 = v3701;

    // 0x142051044: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t501;
    *(uint8_t*)0x7fff001fed1e = t502;
    *(uint8_t*)0x7fff001fed1d = t503;
    *(uint8_t*)0x7fff001fed1c = t504;
    *(uint8_t*)0x7fff001fed1b = t505;
    *(uint8_t*)0x7fff001fed1a = t506;
    *(uint8_t*)0x7fff001fed19 = t507;
    *(uint64_t*)0x7fff001fed18 = v3714;

    // 0x142051052: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t508;
    *(uint8_t*)0x7fff001fecde = t509;
    *(uint8_t*)0x7fff001fecdd = t510;
    *(uint8_t*)0x7fff001fecdc = t511;
    *(uint8_t*)0x7fff001fecdb = t512;
    *(uint8_t*)0x7fff001fecda = t513;
    *(uint8_t*)0x7fff001fecd9 = t514;
    *(uint64_t*)0x7fff001fecd8 = v3727;

    // 0x142051060: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3740;

    // 0x14205106e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3753;

    // 0x14205107c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t515;
    *(uint8_t*)0x7fff001fecc6 = t516;
    *(uint8_t*)0x7fff001fecc5 = t517;
    *(uint8_t*)0x7fff001fecc4 = t518;
    *(uint8_t*)0x7fff001fecc3 = t519;
    *(uint8_t*)0x7fff001fecc2 = t520;
    *(uint8_t*)0x7fff001fecc1 = t521;
    *(uint64_t*)0x7fff001fecc0 = v3766;

    // 0x142051091: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3781;

    // 0x1420510a3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3796;

    // 0x1420510af: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x1420510d4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3848;

    // 0x142051133: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf2;
    *(uint64_t*)0x7fff001fed00 = v3952;

    // 0x142051150: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf2;
    *(uint64_t*)0x7fff001ff030 = v3981;

    // 0x142051198: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x9e;
    *(uint8_t*)0x7fff001fecf6 = 0xab;
    *(uint8_t*)0x7fff001fecf5 = 0xc1;
    *(uint8_t*)0x7fff001fecf4 = 0xa1;
    *(uint8_t*)0x7fff001fecf3 = 0x75;
    *(uint8_t*)0x7fff001fecf2 = 0x57;
    *(uint8_t*)0x7fff001fecf1 = 0xcf;
    *(uint64_t*)0x7fff001fecf0 = v4066;

    // 0x1420511ae: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4093;

    // 0x1420511b9: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4112;

    // 0x1420511d8: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint128_t*)0x7fff001ff020 = 0x0;

    // 0x14205121f: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x2;
    *(uint32_t*)0x7fff001ff048 = 0x2;

    // 0x142051264: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint32_t*)0x7fff001ff040 = 0x0;

    // 0x1420512a7: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x14205137e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = v1039;
    *(uint8_t*)0x7fff001fedbe = v1037;
    *(uint8_t*)0x7fff001fedbd = v1035;
    *(uint8_t*)0x7fff001fedbc = v1033;
    *(uint8_t*)0x7fff001fedbb = v1031;
    *(uint8_t*)0x7fff001fedba = v1029;
    *(uint8_t*)0x7fff001fedb9 = v1027;
    *(uint64_t*)0x7fff001fedb8 = v4637;

    // 0x1420513a6: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t522;
    *(uint8_t*)0x7fff001fed26 = t523;
    *(uint8_t*)0x7fff001fed25 = t524;
    *(uint8_t*)0x7fff001fed24 = t525;
    *(uint8_t*)0x7fff001fed23 = t526;
    *(uint8_t*)0x7fff001fed22 = t527;
    *(uint8_t*)0x7fff001fed21 = t528;
    *(uint64_t*)0x7fff001fed20 = v4694;

    // 0x1420513e4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t529;
    *(uint8_t*)0x7fff001fed2e = t530;
    *(uint8_t*)0x7fff001fed2d = t531;
    *(uint8_t*)0x7fff001fed2c = t532;
    *(uint8_t*)0x7fff001fed2b = t533;
    *(uint8_t*)0x7fff001fed2a = t534;
    *(uint8_t*)0x7fff001fed29 = t535;
    *(uint64_t*)0x7fff001fed28 = v4764;

    // 0x142051514: cmp r9, rax
    *(bytes<0>*)<sym> = t536;

    // 0x14205151f: and eax, esi
    *(bytes<0>*)<sym> = t537;

    // 0x142051521: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t538;
    *(uint8_t*)0x7fff001fee06 = t539;
    *(uint8_t*)0x7fff001fee05 = t540;
    *(uint8_t*)0x7fff001fee04 = t541;
    *(uint8_t*)0x7fff001fee03 = t542;
    *(uint8_t*)0x7fff001fee02 = t543;
    *(uint8_t*)0x7fff001fee01 = t544;
    *(uint64_t*)0x7fff001fee00 = v5129;

    // 0x142051629: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x2e;

    // 0x142051634: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5451;

    // 0x142051679: and r10d, r15d
    *(bytes<0>*)<sym> = t545;

    // 0x14205167f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t546;
    *(uint8_t*)0x7fff001fee0e = t547;
    *(uint8_t*)0x7fff001fee0d = t548;
    *(uint8_t*)0x7fff001fee0c = t549;
    *(uint8_t*)0x7fff001fee0b = t550;
    *(uint8_t*)0x7fff001fee0a = t551;
    *(uint8_t*)0x7fff001fee09 = t552;
    *(uint64_t*)0x7fff001fee08 = v5542;

    // 0x1420517b2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5904;

    // 0x1420517f1: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x53;
    *(uint8_t*)0x7fff001fed36 = 0x8a;
    *(uint8_t*)0x7fff001fed35 = 0xa7;
    *(uint8_t*)0x7fff001fed34 = 0x26;
    *(uint8_t*)0x7fff001fed33 = 0x15;
    *(uint8_t*)0x7fff001fed32 = 0x9;
    *(uint8_t*)0x7fff001fed31 = 0xd5;
    *(uint64_t*)0x7fff001fed30 = v5988;

    // 0x142051844: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x1a;
    *(uint8_t*)0x7fff001fed3e = 0x34;
    *(uint8_t*)0x7fff001fed3d = 0x82;
    *(uint8_t*)0x7fff001fed3c = 0xa6;
    *(uint8_t*)0x7fff001fed3b = 0xe2;
    *(uint8_t*)0x7fff001fed3a = 0xdc;
    *(uint8_t*)0x7fff001fed39 = 0x59;
    *(uint64_t*)0x7fff001fed38 = v6101;

    // 0x14205185a: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6145;

    // 0x142051899: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6231;

    // 0x1420518b4: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t553;
    *(uint8_t*)0x7fff001fed96 = t554;
    *(uint8_t*)0x7fff001fed95 = t555;
    *(uint8_t*)0x7fff001fed94 = t556;
    *(uint8_t*)0x7fff001fed93 = t557;
    *(uint8_t*)0x7fff001fed92 = t558;
    *(uint8_t*)0x7fff001fed91 = t559;
    *(uint64_t*)0x7fff001fed90 = v6279;

    // 0x142051902: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t560;
    *(uint8_t*)0x7fff001fedf6 = t561;
    *(uint8_t*)0x7fff001fedf5 = t562;
    *(uint8_t*)0x7fff001fedf4 = t563;
    *(uint8_t*)0x7fff001fedf3 = t564;
    *(uint8_t*)0x7fff001fedf2 = t565;
    *(uint8_t*)0x7fff001fedf1 = t566;
    *(uint64_t*)0x7fff001fedf0 = v6388;

    // 0x14205190b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t567;
    *(uint8_t*)0x7fff001fed56 = t568;
    *(uint8_t*)0x7fff001fed55 = t569;
    *(uint8_t*)0x7fff001fed54 = t570;
    *(uint8_t*)0x7fff001fed53 = t571;
    *(uint8_t*)0x7fff001fed52 = t572;
    *(uint8_t*)0x7fff001fed51 = t573;
    *(uint64_t*)0x7fff001fed50 = v6407;

    // 0x142051915: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t574;
    *(uint8_t*)0x7fff001fee26 = t575;
    *(uint8_t*)0x7fff001fee25 = t576;
    *(uint8_t*)0x7fff001fee24 = t577;
    *(uint8_t*)0x7fff001fee23 = t578;
    *(uint8_t*)0x7fff001fee22 = t579;
    *(uint8_t*)0x7fff001fee21 = t580;
    *(uint64_t*)0x7fff001fee20 = v6422;

    // 0x14205191d: mov eax, edx
    *(bytes<0>*)<sym> = t581;

    // 0x14205191f: and eax, 0x1d110c2
    *(bytes<0>*)<sym> = t582;

    // 0x142051924: add eax, eax
    *(bytes<0>*)<sym> = t583;

    // 0x142051926: mov edi, edx
    *(bytes<0>*)<sym> = t581;

    // 0x142051928: sub edi, eax
    *(bytes<0>*)<sym> = t584;

    // 0x14205192f: add edi, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x142051936: and edi, esi
    *(bytes<0>*)<sym> = t586;

    // 0x142051949: and esi, 0x40ac377
    *(bytes<0>*)<sym> = t587;

    // 0x14205194f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t588;
    *(uint8_t*)0x7fff001fed46 = t589;
    *(uint8_t*)0x7fff001fed45 = t590;
    *(uint8_t*)0x7fff001fed44 = t591;
    *(uint8_t*)0x7fff001fed43 = t592;
    *(uint8_t*)0x7fff001fed42 = t593;
    *(uint8_t*)0x7fff001fed41 = t594;
    *(uint64_t*)0x7fff001fed40 = v6517;

    // 0x142051956: lea r12d, [rdx + rcx]
    *(bytes<0>*)<sym> = t595;

    // 0x142051962: and r12d, edx
    *(bytes<0>*)<sym> = t596;

    // 0x142051968: cmp r12d, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x142051972: add r8d, r11d
    *(bytes<0>*)<sym> = t598;

    // 0x142051975: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t599;
    *(uint8_t*)0x7fff001fed4e = t600;
    *(uint8_t*)0x7fff001fed4d = t601;
    *(uint8_t*)0x7fff001fed4c = t602;
    *(uint8_t*)0x7fff001fed4b = t603;
    *(uint8_t*)0x7fff001fed4a = t604;
    *(uint8_t*)0x7fff001fed49 = t605;
    *(uint64_t*)0x7fff001fed48 = v6570;

    // 0x14205197c: sub r8d, esi
    *(bytes<0>*)<sym> = t606;

    // 0x14205197f: neg eax
    *(bytes<0>*)<sym> = t607;

    // 0x142051981: add eax, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x142051984: add eax, 0x9d110c1
    *(bytes<0>*)<sym> = t609;

    // 0x142051989: and eax, edx
    *(bytes<0>*)<sym> = t610;

    // 0x14205198d: cmp eax, edx
    *(bytes<0>*)<sym> = t611;

    // 0x14205199a: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t612;
    *(uint8_t*)0x7fff001fed5e = t613;
    *(uint8_t*)0x7fff001fed5d = t614;
    *(uint8_t*)0x7fff001fed5c = t615;
    *(uint8_t*)0x7fff001fed5b = t616;
    *(uint8_t*)0x7fff001fed5a = t617;
    *(uint8_t*)0x7fff001fed59 = t618;
    *(uint64_t*)0x7fff001fed58 = v6496;

    // 0x1420519a1: cmp r13d, eax
    *(bytes<0>*)<sym> = t619;

    // 0x1420519aa: cmp r13d, r12d
    *(bytes<0>*)<sym> = t620;

    // 0x1420519b1: lea eax, [rdi + r8]
    *(bytes<0>*)<sym> = t621;

    // 0x1420519b5: sub r8d, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1420519bd: add r8d, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x1420519c3: and ecx, ebx
    *(bytes<0>*)<sym> = t624;

    // 0x1420519c5: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = t625;
    *(uint8_t*)0x7fff001feda6 = t626;
    *(uint8_t*)0x7fff001feda5 = t627;
    *(uint8_t*)0x7fff001feda4 = t628;
    *(uint32_t*)0x7fff001feda4 = v6722;

    // 0x1420519d3: or r12d, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x1420519d6: sub eax, r10d
    *(bytes<0>*)<sym> = t630;

    // 0x1420519db: and ecx, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x1420519dd: add eax, 0xa0563ba
    *(bytes<0>*)<sym> = t632;

    // 0x1420519e4: and esi, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x1420519e6: sub eax, edx
    *(bytes<0>*)<sym> = t634;

    // 0x1420519e8: sub eax, r12d
    *(bytes<0>*)<sym> = t635;

    // 0x1420519f3: and ebx, r13d
    *(bytes<0>*)<sym> = t636;

    // 0x142051a04: cmp ecx, 0x5fa9e45
    *(bytes<0>*)<sym> = t637;

    // 0x142051a15: cmp esi, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x142051a1d: add r12d, edx
    *(bytes<0>*)<sym> = t639;

    // 0x142051a20: neg r12d
    *(bytes<0>*)<sym> = t640;

    // 0x142051a23: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = t641;

    // 0x142051a31: cmp ebx, esi
    *(bytes<0>*)<sym> = t642;

    // 0x142051a4a: movzx ecx, cl
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x142051a82: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7024;

    // 0x142051a8d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t645;
    *(uint8_t*)0x7fff001fedf6 = t646;
    *(uint8_t*)0x7fff001fedf5 = t647;
    *(uint8_t*)0x7fff001fedf4 = t648;
    *(uint8_t*)0x7fff001fedf3 = t649;
    *(uint8_t*)0x7fff001fedf2 = t650;
    *(uint8_t*)0x7fff001fedf1 = t651;
    *(uint64_t*)0x7fff001fedf0 = v7046;

    // 0x142051adf: lea ebx, [r15 + rax]
    *(bytes<0>*)<sym> = t652;

    // 0x142051ae8: and ebx, eax
    *(bytes<0>*)<sym> = t653;

    // 0x142051b37: cmp ebx, r9d
    *(bytes<0>*)<sym> = t654;

    // 0x142051b3e: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = t655;

    // 0x142051b4f: cmp dword ptr [rbp - 0x8c], ebx
    *(bytes<0>*)<sym> = t656;

    // 0x142051b5f: add r9d, r10d
    *(bytes<0>*)<sym> = t657;

    // 0x142051b62: neg r9d
    *(bytes<0>*)<sym> = t658;

    // 0x142051b65: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t659;

    // 0x142051b90: movzx esi, r11b
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x142051be6: movzx edx, dl
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x142051c40: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t664;
    *(uint8_t*)0x7fff001fede6 = t665;
    *(uint8_t*)0x7fff001fede5 = t666;
    *(uint8_t*)0x7fff001fede4 = t667;
    *(uint8_t*)0x7fff001fede3 = t668;
    *(uint8_t*)0x7fff001fede2 = t669;
    *(uint8_t*)0x7fff001fede1 = t670;
    *(uint64_t*)0x7fff001fede0 = v7605;

    // 0x142051c4d: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t671;
    *(uint8_t*)0x7fff001fedd6 = t672;
    *(uint8_t*)0x7fff001fedd5 = t673;
    *(uint8_t*)0x7fff001fedd4 = t674;
    *(uint8_t*)0x7fff001fedd3 = t550;
    *(uint8_t*)0x7fff001fedd2 = t551;
    *(uint8_t*)0x7fff001fedd1 = t552;
    *(uint64_t*)0x7fff001fedd0 = v7637;

    // 0x142051c68: or eax, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x142051c6b: lea esi, [rcx + r9]
    *(bytes<0>*)<sym> = t675;

    // 0x142051c7c: mov eax, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x142051c7f: and eax, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x142051c82: and ecx, r11d
    *(bytes<0>*)<sym> = t677;

    // 0x142051c92: mov r13d, r8d
    *(bytes<0>*)<sym> = t678;

    // 0x142051c95: and r13d, r11d
    *(bytes<0>*)<sym> = t679;

    // 0x142051c9f: lea r15d, [r9 + r8]
    *(bytes<0>*)<sym> = t678;

    // 0x142051ca3: or r8d, r9d
    *(bytes<0>*)<sym> = t678;

    // 0x142051ca8: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142051cb0: cmp esi, ecx
    *(bytes<0>*)<sym> = t680;

    // 0x142051cbc: and eax, r11d
    *(bytes<0>*)<sym> = t681;

    // 0x142051cc2: sub r15d, r10d
    *(bytes<0>*)<sym> = t682;

    // 0x142051cc5: and r11d, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x142051cde: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7875;

    // 0x142051cec: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142051d0b: mov qword ptr [r12 + r13], r15
    *(uint8_t*)0x7fff001ff00f = t684;
    *(uint8_t*)0x7fff001ff00e = t685;
    *(uint8_t*)0x7fff001ff00d = t686;
    *(uint8_t*)0x7fff001ff00c = t687;
    *(uint8_t*)0x7fff001ff00b = t688;
    *(uint8_t*)0x7fff001ff00a = t689;
    *(uint8_t*)0x7fff001ff009 = t690;
    *(uint64_t*)0x7fff001ff008 = v7922;

    // 0x142051d12: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142051d23: cmp r11d, eax
    *(bytes<0>*)<sym> = t691;

    // 0x142051d34: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t692;
    *(uint8_t*)0x7fff001fee46 = t693;
    *(uint8_t*)0x7fff001fee45 = t694;
    *(uint8_t*)0x7fff001fee44 = t695;
    *(uint8_t*)0x7fff001fee43 = t696;
    *(uint8_t*)0x7fff001fee42 = t697;
    *(uint8_t*)0x7fff001fee41 = t698;
    *(uint64_t*)0x7fff001fee40 = v7976;

    // 0x142051d3c: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t699;
    *(uint8_t*)0x7fff001fee4e = t700;
    *(uint8_t*)0x7fff001fee4d = t701;
    *(uint8_t*)0x7fff001fee4c = t702;
    *(uint8_t*)0x7fff001fee4b = t703;
    *(uint8_t*)0x7fff001fee4a = t704;
    *(uint8_t*)0x7fff001fee49 = t705;
    *(uint64_t*)0x7fff001fee48 = v7989;

    // 0x142051d41: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t706;
    *(uint8_t*)0x7fff001fee76 = t707;
    *(uint8_t*)0x7fff001fee75 = t708;
    *(uint8_t*)0x7fff001fee74 = t709;
    *(uint8_t*)0x7fff001fee73 = t710;
    *(uint8_t*)0x7fff001fee72 = t711;
    *(uint8_t*)0x7fff001fee71 = t712;
    *(uint64_t*)0x7fff001fee70 = v7470;

    // 0x142051d46: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t713;
    *(uint8_t*)0x7fff001fee8e = t714;
    *(uint8_t*)0x7fff001fee8d = t715;
    *(uint8_t*)0x7fff001fee8c = t716;
    *(uint8_t*)0x7fff001fee8b = t717;
    *(uint8_t*)0x7fff001fee8a = t718;
    *(uint8_t*)0x7fff001fee89 = t719;
    *(uint64_t*)0x7fff001fee88 = v7583;

    // 0x142051d4b: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t720;
    *(uint8_t*)0x7fff001fee96 = t721;
    *(uint8_t*)0x7fff001fee95 = t722;
    *(uint8_t*)0x7fff001fee94 = t723;
    *(uint8_t*)0x7fff001fee93 = t724;
    *(uint8_t*)0x7fff001fee92 = t725;
    *(uint8_t*)0x7fff001fee91 = t726;
    *(uint64_t*)0x7fff001fee90 = v7666;

    // 0x142051d53: add r8d, r10d
    *(bytes<0>*)<sym> = t727;

    // 0x142051d56: neg r8d
    *(bytes<0>*)<sym> = t728;

    // 0x142051d59: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t729;

    // 0x142051d87: movzx ecx, dil
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x142051df7: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t732;
    *(uint8_t*)0x7fff001fef2e = t733;
    *(uint8_t*)0x7fff001fef2d = t734;
    *(uint8_t*)0x7fff001fef2c = t735;
    *(uint8_t*)0x7fff001fef2b = t736;
    *(uint8_t*)0x7fff001fef2a = t737;
    *(uint8_t*)0x7fff001fef29 = t738;
    *(uint64_t*)0x7fff001fef28 = v8249;

    // 0x142051e4b: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t739;
    *(uint8_t*)0x7fff001fef36 = t740;
    *(uint8_t*)0x7fff001fef35 = t741;
    *(uint8_t*)0x7fff001fef34 = t742;
    *(uint8_t*)0x7fff001fef33 = t743;
    *(uint8_t*)0x7fff001fef32 = t744;
    *(uint8_t*)0x7fff001fef31 = t745;
    *(uint64_t*)0x7fff001fef30 = v8338;

    // 0x142051e82: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t746;
    *(uint8_t*)0x7fff001fef3e = t747;
    *(uint8_t*)0x7fff001fef3d = t748;
    *(uint8_t*)0x7fff001fef3c = t749;
    *(uint8_t*)0x7fff001fef3b = t750;
    *(uint8_t*)0x7fff001fef3a = t751;
    *(uint8_t*)0x7fff001fef39 = t752;
    *(uint64_t*)0x7fff001fef38 = v8392;

    // 0x142051ef1: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t753;
    *(uint8_t*)0x7fff001fef46 = t754;
    *(uint8_t*)0x7fff001fef45 = t755;
    *(uint8_t*)0x7fff001fef44 = t756;
    *(uint8_t*)0x7fff001fef43 = t757;
    *(uint8_t*)0x7fff001fef42 = t758;
    *(uint8_t*)0x7fff001fef41 = t759;
    *(uint64_t*)0x7fff001fef40 = v8472;

    // 0x142051f4f: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t760;
    *(uint8_t*)0x7fff001fef9e = t761;
    *(uint8_t*)0x7fff001fef9d = t762;
    *(uint8_t*)0x7fff001fef9c = t763;
    *(uint8_t*)0x7fff001fef9b = t764;
    *(uint8_t*)0x7fff001fef9a = t765;
    *(uint8_t*)0x7fff001fef99 = t766;
    *(uint64_t*)0x7fff001fef98 = v8464;

    // 0x142051f57: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8635;

    // 0x142051f5f: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8627;

    // 0x142052009: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t767;
    *(uint8_t*)0x7fff001fefb6 = t768;
    *(uint8_t*)0x7fff001fefb5 = t769;
    *(uint8_t*)0x7fff001fefb4 = t770;
    *(uint8_t*)0x7fff001fefb3 = t771;
    *(uint8_t*)0x7fff001fefb2 = t772;
    *(uint8_t*)0x7fff001fefb1 = t773;
    *(uint64_t*)0x7fff001fefb0 = v8883;

    // 0x142052058: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xb0;
    *(uint8_t*)0x7fff001fefde = 0x3e;
    *(uint8_t*)0x7fff001fefdd = 0xea;
    *(uint8_t*)0x7fff001fefdc = 0xf;
    *(uint8_t*)0x7fff001fefdb = 0xd8;
    *(uint8_t*)0x7fff001fefda = 0x8c;
    *(uint8_t*)0x7fff001fefd9 = 0x56;
    *(uint64_t*)0x7fff001fefd8 = v8958;

    // 0x1403f5738: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x57;
    *(uint64_t*)0x7fff001fee38 = 0x1403f573d;

    // 0x1403f5745: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x57;
    *(uint64_t*)0x7fff001feff8 = 0x1403f5749;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t774;
    *(uint8_t*)0x7fff001ff2f0 = t774;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t775;
    *(uint8_t*)0x7fff001ff2f0 = t775;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t776;
    *(uint8_t*)0x7fff001ff2f0 = t776;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t777;
    *(uint8_t*)0x7fff001ff2f0 = t777;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t778;
    *(uint8_t*)0x7fff001ff2f0 = t778;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t779;
    *(uint8_t*)0x7fff001ff2f0 = t779;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t780;
    *(uint8_t*)0x7fff001ff2f0 = t780;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t781;
    *(uint8_t*)0x7fff001ff2f0 = t781;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t782;
    *(uint8_t*)0x7fff001ff2f0 = t782;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t783;
    *(uint8_t*)0x7fff001ff2f0 = t783;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t784;
    *(uint8_t*)0x7fff001ff2f0 = t784;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t785;
    *(uint8_t*)0x7fff001ff2f0 = t785;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t786;
    *(uint8_t*)0x7fff001ff2f0 = t786;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t787;
    *(uint8_t*)0x7fff001ff2f0 = t787;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t788;
    *(uint8_t*)0x7fff001ff2f0 = t788;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t789;
    *(uint8_t*)0x7fff001ff2f0 = t789;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t790;
    *(uint8_t*)0x7fff001ff2f0 = t790;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t791;
    *(uint8_t*)0x7fff001ff2f0 = t791;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t792;
    *(uint8_t*)0x7fff001ff2f0 = t792;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t793;
    *(uint8_t*)0x7fff001ff2f0 = t793;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t794;
    *(uint8_t*)0x7fff001ff2f0 = t794;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t795;
    *(uint8_t*)0x7fff001ff2f0 = t795;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t796;
    *(uint8_t*)0x7fff001ff2f0 = t796;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t797;
    *(uint8_t*)0x7fff001ff2f0 = t797;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t798;
    *(uint8_t*)0x7fff001ff2f0 = t798;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t799;
    *(uint8_t*)0x7fff001ff2f0 = t799;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t800;
    *(uint8_t*)0x7fff001ff2f0 = t800;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t801;
    *(uint8_t*)0x7fff001ff2f0 = t801;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t802;
    *(uint8_t*)0x7fff001ff2f0 = t802;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t803;
    *(uint8_t*)0x7fff001ff2f0 = t803;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t804;
    *(uint8_t*)0x7fff001ff2f0 = t804;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t805;
    *(uint8_t*)0x7fff001ff2f0 = t805;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t806;
    *(uint8_t*)0x7fff001ff2f0 = t806;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t807;
    *(uint8_t*)0x7fff001ff2f0 = t807;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t808;
    *(uint8_t*)0x7fff001ff2f0 = t808;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t809;
    *(uint8_t*)0x7fff001ff2f0 = t809;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t810;
    *(uint8_t*)0x7fff001ff2f0 = t810;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t811;
    *(uint8_t*)0x7fff001ff2f0 = t811;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t812;
    *(uint8_t*)0x7fff001ff2f0 = t812;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t813;
    *(uint8_t*)0x7fff001ff2f0 = t813;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t814;
    *(uint8_t*)0x7fff001ff2f0 = t814;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t815;
    *(uint8_t*)0x7fff001ff2f0 = t815;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t816;
    *(uint8_t*)0x7fff001ff2f0 = t816;
```
