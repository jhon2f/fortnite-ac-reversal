# Devirtualized pseudocode — chain bdll_1803f504f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f504f` |
| seed | `0x20b9d5f057e7fd9` |
| insns_emulated | `3762` |
| expected_insns | `1039` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7c6ac4496dc420f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1012 |
| raw mem_writes | 6501 |
| stmts after lifting | 2363 |
| constant-only writes before fold | 1025 |
| constant-only writes after fold  | 1025 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 532 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0xe5698314a34ef734
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xa7c6ac4496dc4211
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2798)
    t2 = zext<?>(v2801)
    t3 = zext<?>(v2809)
    t4 = zext<?>(v2812)
    t5 = (v2822 >> 0x18)
    t6 = zext<?>(v2855)
    t7 = zext<?>(v2858)
    t8 = zext<?>(v2874)
    t9 = zext<?>(v2877)
   t10 = zext<?>(v2888)
   t11 = (v2878 << 0x18)
   t12 = (v2813 | v2896)
   t13 = (v2824 >> 0x30)
   t14 = zext<?>(v2936)
   t15 = concat(extract<63:16>(v2937), (extract<15:0>(v2910) + zext<?>(v2930)))
   t16 = zext<?>(v2948)
   t17 = (v2949 << 0x30)
   t18 = (v2903 & v2958)
   t19 = (v2960 | v2951)
   t20 = (v3034 - v2967)
   t21 = (v3046 + v2247)
   t22 = (v3284 + v3341)
   t23 = zext<?>(v3722)
   t24 = zext<?>(v3725)
   t25 = concat(0x0, ((v3742 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3752)
   t27 = (v3761 << 0x18)
   t28 = (v3726 | v3763)
   t29 = concat(0x0, ((v3789 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3793)
   t31 = zext<?>(v3801)
   t32 = (v3770 & v3810)
   t33 = (v3802 << 0x30)
   t34 = (v3812 | v3819)
   t35 = (v3833 - v3826)
   t36 = zext<?>(v3860)
   t37 = zext<?>(v3881)
   t38 = zext<?>(v3886)
   t39 = zext<?>(v3894)
   t40 = zext<?>(v3902)
   t41 = zext<?>(v3912)
   t42 = zext<?>(v3931)
   t43 = zext<?>(v3992)
   t44 = zext<?>(v4016)
   t45 = zext<?>(v4024)
   t46 = zext<?>(v4032)
   t47 = zext<?>(v4042)
   t48 = zext<?>(v4045)
   t49 = concat(extract<63:8>(v4040), 0x0)
   t50 = concat(0x0, extract<7:0>(v4045))
   t51 = zext<?>(v4191)
   t52 = zext<?>(v4200)
   t53 = zext<?>(v4203)
   t54 = zext<?>(v4211)
   t55 = concat(0x0, 0x0, 0x0, 0x0, v4220, v4221, v4222, v4223)
   t56 = (v4390 * v3258)
   t57 = zext<?>(v4443)
   t58 = zext<?>(v4446)
   t59 = zext<?>(v4454)
   t60 = zext<?>(v4457)
   t61 = (v4465 >> 0x15)
   t62 = (v4474 >> 0x15)
   t63 = zext<?>(v4483)
   t64 = zext<?>(v4486)
   t65 = concat(0x0, (((~(v4503) & ~(v4507)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4511)
   t67 = zext<?>(v4520)
   t68 = (v4521 << 0x15)
   t69 = (v4458 | v4531)
   t70 = zext<?>(v4547)
   t71 = (v4555 >> 0x2a)
   t72 = (v4564 >> 0x2a)
   t73 = zext<?>(v4573)
   t74 = zext<?>(v4576)
   t75 = concat(0x0, (((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0))
   t76 = concat(0x0, ((v4613 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4617)
   t78 = zext<?>(v4620)
   t79 = zext<?>(v4628)
   t80 = zext<?>(v4636)
   t81 = zext<?>(v4645)
   t82 = (v4646 << 0x2a)
   t83 = (v4538 & v4663)
   t84 = (v4665 | v4656)
   t85 = (v4402 >> 0x3f)
   t86 = (v4437 >> 0x3f)
   t87 = zext<?>(v4693)
   t88 = zext<?>(v4703)
   t89 = concat(0x1fff, (((~(v4713) & ~(v4717)) == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((v4613 == 1) ? 0x1 : 0x0) & (((~(v4503) & ~(v4507)) == 1) ? 0x1 : 0x0)))
   t91 = concat(0x0, ((((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0) | (((v4613 == 1) ? 0x1 : 0x0) & (((~(v4503) & ~(v4507)) == 1) ? 0x1 : 0x0))))
   t92 = concat(0x0, ((v4740 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, (((v4740 == 1) ? 0x1 : 0x0) & ((((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0) | (((v4613 == 1) ? 0x1 : 0x0) & (((~(v4503) & ~(v4507)) == 1) ? 0x1 : 0x0)))))
   t94 = concat(0x0, ((((v4740 == 1) ? 0x1 : 0x0) & ((((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0) | (((v4613 == 1) ? 0x1 : 0x0) & (((~(v4503) & ~(v4507)) == 1) ? 0x1 : 0x0)))) | (((~(v4713) & ~(v4717)) == 1) ? 0x1 : 0x0)))
   t95 = concat(0x0, (((((v4740 == 1) ? 0x1 : 0x0) & ((((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0) | (((v4613 == 1) ? 0x1 : 0x0) & (((~(v4503) & ~(v4507)) == 1) ? 0x1 : 0x0)))) | (((~(v4713) & ~(v4717)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4693)))
   t96 = zext<?>(v4766)
   t97 = (v4767 << 0x3f)
   t98 = ((extract<0:0>((v4672 >> 0x3f)) == 0) ? v4672 : (v4672 & (v4672 - 0x8000000000000000)))
   t99 = (v4777 | v4769)
  t100 = (v4788 ^ v4786)
  t101 = (v4790 * v4786)
  t102 = (v4801 >> 0x3c)
  t103 = (v4810 >> 0x20)
  t104 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
  t105 = (v4828 ^ v4826)
  t106 = (v4830 * v4826)
  t107 = (v4841 >> 0x3c)
  t108 = (v4850 >> 0x20)
  t109 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
  t110 = (v4819 ^ v4797)
  t111 = (v4866 * v4786)
  t112 = (v4859 ^ v4837)
  t113 = (v4877 * v4826)
  t114 = (v4873 ^ v4884)
  t115 = (v4895 ^ v4888)
  t116 = (v4906 ^ v4904)
  t117 = (v4919 * v4904)
  t118 = (v4930 >> 0x3c)
  t119 = (v4939 >> 0x20)
  t120 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
  t121 = (v4948 ^ v4926)
  t122 = (v4955 * v4904)
  t123 = (v4962 ^ v4884)
  t124 = (v4973 ^ v4966)
  t125 = (v4975 | v4897)
  t126 = concat(0x0, ((v4994 == 1) ? 0x1 : 0x0))
  t127 = (v4779 ^ v4998)
  t128 = (v5000 * v4998)
  t129 = (v5011 >> 0x3c)
  t130 = (v5020 >> 0x20)
  t131 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
  t132 = (v5029 ^ v5007)
  t133 = (v5036 * v4998)
  t134 = (v5043 ^ v4884)
  t135 = concat(0x0, ((v5062 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5068)
  t137 = (v5097 * v5069)
  t138 = (v5111 + v5099)
  t139 = (v5240 ^ v5236)
  t140 = (v5242 * v5236)
  t141 = (v5253 >> 0x3c)
  t142 = (v5262 >> 0x20)
  t143 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
  t144 = (v5280 ^ v5278)
  t145 = (v5284 * v5278)
  t146 = (v5295 >> 0x3c)
  t147 = (v5304 >> 0x20)
  t148 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
  t149 = (v5271 ^ v5249)
  t150 = (v5320 * v5236)
  t151 = (v5313 ^ v5291)
  t152 = (v5331 * v5278)
  t153 = (v5344 ^ v5342)
  t154 = (v5346 * v5342)
  t155 = (v5357 >> 0x3c)
  t156 = (v5366 >> 0x20)
  t157 = (v5368 >> (zext<64>(extract<7:0>(v5359)) & 0x3f))
  t158 = (v5375 ^ v5353)
  t159 = (v5382 * v5342)
  t160 = (v5389 ^ v5338)
  t161 = (v5402 ^ v5400)
  t162 = (v5404 * v5400)
  t163 = (v5415 >> 0x3c)
  t164 = (v5424 >> 0x20)
  t165 = (v5426 >> (zext<64>(extract<7:0>(v5417)) & 0x3f))
  t166 = (v5440 ^ v5393)
  t167 = (v5433 ^ v5411)
  t168 = (v5449 * v5400)
  t169 = (v5456 ^ v5338)
  t170 = (v5467 ^ v5460)
  t171 = (v5327 ^ v5338)
  t172 = (v5494 + v5476)
  t173 = (v5469 | v5442)
  t174 = concat(0x0, ((v5516 == 1) ? 0x1 : 0x0))
  t175 = (v5522 ^ v5520)
  t176 = (v5524 * v5520)
  t177 = (v5535 >> 0x3c)
  t178 = (v5544 >> 0x20)
  t179 = (v5546 >> (zext<64>(extract<7:0>(v5537)) & 0x3f))
  t180 = (v5553 ^ v5531)
  t181 = (v5560 * v5520)
  t182 = (v5567 ^ v5338)
  t183 = concat(0x0, ((v5586 == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5592)
  t185 = (v5615 ^ v5613)
  t186 = (v5617 * v5613)
  t187 = (v5628 >> 0x3c)
  t188 = (v5637 >> 0x20)
  t189 = (v5639 >> (zext<64>(extract<7:0>(v5630)) & 0x3f))
  t190 = (v5282 ^ v5653)
  t191 = (v5657 * v5653)
  t192 = (v5668 >> 0x3c)
  t193 = (v5677 >> 0x20)
  t194 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
  t195 = (v5646 ^ v5624)
  t196 = (v5693 * v5613)
  t197 = (v5686 ^ v5664)
  t198 = (v5704 * v5653)
  t199 = (v5700 ^ v5711)
  t200 = (v5722 ^ v5715)
  t201 = (v5733 ^ v5731)
  t202 = (v5735 * v5731)
  t203 = (v5746 >> 0x3c)
  t204 = (v5755 >> 0x20)
  t205 = (v5757 >> (zext<64>(extract<7:0>(v5748)) & 0x3f))
  t206 = (v5764 ^ v5742)
  t207 = (v5771 * v5731)
  t208 = (v5778 ^ v5711)
  t209 = (v5789 ^ v5782)
  t210 = (v5800 ^ v5798)
  t211 = (v5802 * v5798)
  t212 = (v5813 >> 0x3c)
  t213 = (v5822 >> 0x20)
  t214 = (v5824 >> (zext<64>(extract<7:0>(v5815)) & 0x3f))
  t215 = (v5791 | v5724)
  t216 = (v5831 ^ v5809)
  t217 = (v5845 * v5798)
  t218 = (v5852 ^ v5711)
  t219 = (v5863 ^ v5856)
  t220 = (v5496 * v5600)
  t221 = (v5898 - v5872)
  t222 = (v5865 | v5838)
  t223 = concat(0x0, ((v5917 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v5923)
  t225 = (v5946 ^ v5944)
  t226 = (v5948 * v5944)
  t227 = (v5959 >> 0x3c)
  t228 = (v5968 >> 0x20)
  t229 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
  t230 = (v5977 ^ v5955)
  t231 = (v5984 * v5944)
  t232 = (v5991 ^ v5711)
  t233 = (v5908 + v5872)
  t234 = (v5995 - v6002)
  t235 = (v6018 + v6010)
  t236 = (v6020 * v5931)
  t237 = (v6028 + v6002)
  t238 = (v6042 ^ v6040)
  t239 = (v6044 * v6040)
  t240 = (v6055 >> 0x3c)
  t241 = (v6064 >> 0x20)
  t242 = (v6066 >> (zext<64>(extract<7:0>(v6057)) & 0x3f))
  t243 = (v6073 ^ v6051)
  t244 = (v6080 * v6040)
  t245 = (v6087 ^ v4884)
  t246 = (v6109 - v6032)
  t247 = (v6091 - v6032)
  t248 = (v6154 ^ v6152)
  t249 = (v6156 * v6152)
  t250 = (v6167 >> 0x3c)
  t251 = (v6176 >> 0x20)
  t252 = (v6178 >> (zext<64>(extract<7:0>(v6169)) & 0x3f))
  t253 = (v6192 + v6144)
  t254 = (v6185 ^ v6163)
  t255 = (v6202 * v6152)
  t256 = (v6215 ^ v6213)
  t257 = (v6217 * v6213)
  t258 = (v6228 >> 0x3c)
  t259 = (v6237 >> 0x20)
  t260 = (v6239 >> (zext<64>(extract<7:0>(v6230)) & 0x3f))
  t261 = (v6246 ^ v6224)
  t262 = (v6253 * v6213)
  t263 = (v6209 ^ v6260)
  t264 = (v6271 ^ v6264)
  t265 = (v6282 ^ v6280)
  t266 = (v6284 * v6280)
  t267 = (v6295 >> 0x3c)
  t268 = (v6304 >> 0x20)
  t269 = (v6306 >> (zext<64>(extract<7:0>(v6297)) & 0x3f))
  t270 = (v6313 ^ v6291)
  t271 = (v6320 * v6280)
  t272 = (v6327 ^ v6260)
  t273 = (v6340 ^ v6338)
  t274 = (v6342 * v6338)
  t275 = (v6353 >> 0x3c)
  t276 = (v6362 >> 0x20)
  t277 = (v6364 >> (zext<64>(extract<7:0>(v6355)) & 0x3f))
  t278 = (v6378 ^ v6331)
  t279 = (v6380 | v6273)
  t280 = (v6371 ^ v6349)
  t281 = (v6394 * v6338)
  t282 = (v6401 ^ v6260)
  t283 = (v6412 ^ v6405)
  t284 = (v6414 | v6387)
  t285 = concat(0x0, ((v6426 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v6432)
  t287 = (v6032 + v3128)
  t288 = (v6476 + v6468)
  t289 = (v6539 ^ v3258)
  t290 = (v6561 - v6554)
  t291 = (v6571 * v5593)
  t292 = (v6554 + v6573)
  t293 = (v6547 - v6577)
  t294 = (v6577 + v6593)
  t295 = (v6593 + v6573)
  t296 = (v6563 - v6605)
  t297 = (v6613 * v5924)
  t298 = (v6621 + v6597)
  t299 = (v6633 - v6625)
  t300 = zext<?>(v6662)
  t301 = zext<?>(v6665)
  t302 = zext<?>(v6673)
  t303 = zext<?>(v6682)
  t304 = zext<?>(v6687)
  t305 = zext<?>(v6695)
  t306 = zext<?>(v6704)
  t307 = zext<?>(v6707)
  t308 = zext<?>(v6716)
  t309 = (v6724 >> 0x15)
  t310 = (v6733 >> 0x14)
  t311 = zext<?>(v6742)
  t312 = concat(0x0, ((v6759 == 1) ? 0x1 : 0x0))
  t313 = concat(0x0, (((~(v6776) & ~(v6780)) == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v6784)
  t315 = zext<?>(v6802)
  t316 = zext<?>(v6807)
  t317 = zext<?>(v6816)
  t318 = (v6817 << 0x15)
  t319 = (v6717 | v6827)
  t320 = zext<?>(v6843)
  t321 = zext<?>(v6851)
  t322 = (v6859 >> 0x2a)
  t323 = (v6660 >> 0x29)
  t324 = zext<?>(v6875)
  t325 = concat(0x0, ((v6892 == 1) ? 0x1 : 0x0))
  t326 = concat(0x0, ((v6912 == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v6916)
  t328 = zext<?>(v6919)
  t329 = zext<?>(v6927)
  t330 = zext<?>(v6935)
  t331 = zext<?>(v6945)
  t332 = zext<?>(v6953)
  t333 = concat(0x0, ((v6974 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v6978)
  t335 = zext<?>(v6981)
  t336 = concat(0x0, (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v7006)
  t338 = (v6834 & v7015)
  t339 = zext<?>(v7024)
  t340 = zext<?>(v7034)
  t341 = zext<?>(v7041)
  t342 = zext<?>(v7049)
  t343 = zext<?>(v7058)
  t344 = zext<?>(v7067)
  t345 = (v7059 << 0x2a)
  t346 = (v7017 | v7082)
  t347 = (v7098 >> 0x3e)
  t348 = (v7096 >> 0x3f)
  t349 = zext<?>(v7114)
  t350 = concat(0x11ee, ((v7124 == 1) ? 0x1 : 0x0))
  t351 = concat(0x0, (((v6912 == 1) ? 0x1 : 0x0) & v6797))
  t352 = concat(0x0, (((v6892 == 1) ? 0x1 : 0x0) | (((v6912 == 1) ? 0x1 : 0x0) & v6797)))
  t353 = concat(0x0, ((v7151 == 1) ? 0x1 : 0x0))
  t354 = concat(0x0, (((v7151 == 1) ? 0x1 : 0x0) & (((v6892 == 1) ? 0x1 : 0x0) | (((v6912 == 1) ? 0x1 : 0x0) & v6797))))
  t355 = concat(0x0, ((((v7151 == 1) ? 0x1 : 0x0) & (((v6892 == 1) ? 0x1 : 0x0) | (((v6912 == 1) ? 0x1 : 0x0) & v6797))) | ((v7124 == 1) ? 0x1 : 0x0)))
  t356 = concat(0x0, (((((v7151 == 1) ? 0x1 : 0x0) & (((v6892 == 1) ? 0x1 : 0x0) | (((v6912 == 1) ? 0x1 : 0x0) & v6797))) | ((v7124 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7114)))
  t357 = concat(extract<63:8>(v7007), (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0))
  t358 = concat(0x0, (((v6974 == 1) ? 0x1 : 0x0) & v6942))
  t359 = concat(0x0, ((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) | (((v6974 == 1) ? 0x1 : 0x0) & v6942)))
  t360 = zext<?>(v7200)
  t361 = concat(extract<63:8>(v7115), ((v7207 == 1) ? 0x1 : 0x0))
  t362 = concat(extract<63:8>(v7115), (((v7207 == 1) ? 0x1 : 0x0) & ((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) | (((v6974 == 1) ? 0x1 : 0x0) & v6942))))
  t363 = -(v6625)
  t364 = ((extract<0:0>((v7089 >> 0x3f)) == 0) ? v7089 : (v7089 & (v7089 - 0x8000000000000000)))
  t365 = (v7230 + v7239)
  t366 = concat(extract<63:8>(v7115), ((((v7207 == 1) ? 0x1 : 0x0) & ((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) | (((v6974 == 1) ? 0x1 : 0x0) & v6942))) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)))
  t367 = concat(extract<63:8>(v7115), (((((v7207 == 1) ? 0x1 : 0x0) & ((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) | (((v6974 == 1) ? 0x1 : 0x0) & v6942))) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)) ^ (((((v7151 == 1) ? 0x1 : 0x0) & (((v6892 == 1) ? 0x1 : 0x0) | (((v6912 == 1) ? 0x1 : 0x0) & v6797))) | ((v7124 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7114))))
  t368 = zext<?>(v7264)
  t369 = (v7265 << 0x3f)
  t370 = (v7241 + v7267)
  t371 = (v7322 * v7324)
  t372 = (v7326 + v7330)
  t373 = (v7332 * v7340)
  t374 = (v7346 + v7342)
  t375 = (v7375 + v7356)
  t376 = (v7356 - v7348)
  t377 = (v7404 + v7396)
  t378 = (v7435 + v7330)
  t379 = (v7437 - v7342)
  t380 = (v7465 - v7342)
  t381 = (v7449 - v7342)
  t382 = (v7457 - v7485)
  t383 = (v7467 - v7485)
  t384 = (v7475 - v7485)
  t385 = (v7485 + v7348)
  t386 = (v7489 * v7521)
  t387 = (v7497 - v7523)
  t388 = (v7505 - v7523)
  t389 = (v7513 + v7523)
  t390 = (v7573 + v7565)
  t391 = (v7659 * v7340)
  t392 = (v7665 + v7661)
  t393 = (v7661 - v7677)
  t394 = (v7700 + v7692)
  t395 = (v7702 * v7521)
  t396 = (v7692 - v7710)
  t397 = (v7722 + v7714)
  t398 = (v7762 + v7754)
  t399 = (v7738 | v7785)
  t400 = (v7799 * v7792)
  t401 = (v7805 + v7801)
  t402 = (v7830 - v7832)
  t403 = -(v7844)
  t404 = (v7846 * v7854)
  t405 = (v7873 - v7856)
  t406 = (v7881 * v7792)
  t407 = (v7895 * v7792)
  t408 = (v7792 | v7854)
  t409 = (v7901 * v7834)
  t410 = (v7908 + v7832)
  t411 = (v7982 + (v3245 - v7356))
  t412 = (v7994 * v7984)
  t413 = (v8005 + v8001)
  t414 = (v8026 + v8028)
  t415 = (v7893 + v8030)
  t416 = (v8057 + v7897)
  t417 = (v8084 + v5476)
  t418 = (v8111 * v5593)
  t419 = (v8113 + v3141)
  t420 = (v8117 + v7677)
  t421 = (v8125 + v7710)
  t422 = (v8149 + v6490)
  t423 = (v8165 + v8157)
  t424 = (v8353 * v8351)
  t425 = (v8359 >> 0x20)
  t426 = (v8368 >> 0x3c)
  t427 = (v8361 >> (zext<64>(extract<7:0>(v8370)) & 0x3f))
  t428 = (v8377 ^ v8355)
  t429 = (v8386 * v8351)
  t430 = (v8393 ^ v8349)
  t431 = (v8404 * v8397)
  t432 = -(v8406)
  t433 = (v8422 * v8397)
  t434 = -(v8424)
  t435 = (v8440 * v8397)
  t436 = -(v8442)
  t437 = (v8458 * v8397)
  t438 = (v8464 ^ v8349)
  t439 = (v8466 ^ v8460)
  t440 = (v8480 * v8397)
  t441 = (v8486 - v8482)
  t442 = extract<63:56>(v2059)
  t443 = extract<55:48>(v2059)
  t444 = extract<47:40>(v2059)
  t445 = extract<39:32>(v2059)
  t446 = extract<31:24>(v2059)
  t447 = extract<23:16>(v2059)
  t448 = extract<15:8>(v2059)
  t449 = extract<63:56>(v2050)
  t450 = extract<55:48>(v2050)
  t451 = extract<47:40>(v2050)
  t452 = extract<39:32>(v2050)
  t453 = extract<31:24>(v2050)
  t454 = extract<23:16>(v2050)
  t455 = extract<15:8>(v2050)
  t456 = extract<63:56>(v2056)
  t457 = extract<55:48>(v2056)
  t458 = extract<47:40>(v2056)
  t459 = extract<39:32>(v2056)
  t460 = extract<31:24>(v2056)
  t461 = extract<23:16>(v2056)
  t462 = extract<15:8>(v2056)
  t463 = extract<63:56>(v2048)
  t464 = extract<55:48>(v2048)
  t465 = extract<47:40>(v2048)
  t466 = extract<39:32>(v2048)
  t467 = extract<31:24>(v2048)
  t468 = extract<23:16>(v2048)
  t469 = extract<15:8>(v2048)
  t470 = extract<63:56>(v2049)
  t471 = extract<55:48>(v2049)
  t472 = extract<47:40>(v2049)
  t473 = extract<39:32>(v2049)
  t474 = extract<31:24>(v2049)
  t475 = extract<23:16>(v2049)
  t476 = extract<15:8>(v2049)
  t477 = extract<63:56>(v2055)
  t478 = extract<55:48>(v2055)
  t479 = extract<47:40>(v2055)
  t480 = extract<39:32>(v2055)
  t481 = extract<31:24>(v2055)
  t482 = extract<23:16>(v2055)
  t483 = extract<15:8>(v2055)
  t484 = extract<63:56>(v2054)
  t485 = extract<55:48>(v2054)
  t486 = extract<47:40>(v2054)
  t487 = extract<39:32>(v2054)
  t488 = extract<31:24>(v2054)
  t489 = extract<23:16>(v2054)
  t490 = extract<15:8>(v2054)
  t491 = extract<63:56>(v2051)
  t492 = extract<55:48>(v2051)
  t493 = extract<47:40>(v2051)
  t494 = extract<39:32>(v2051)
  t495 = extract<31:24>(v2051)
  t496 = extract<23:16>(v2051)
  t497 = extract<15:8>(v2051)
  t498 = extract<63:56>(v2247)
  t499 = extract<55:48>(v2247)
  t500 = extract<47:40>(v2247)
  t501 = extract<39:32>(v2247)
  t502 = extract<31:24>(v2247)
  t503 = extract<23:16>(v2247)
  t504 = extract<15:8>(v2247)
  t505 = extract<63:56>(v2058)
  t506 = extract<55:48>(v2058)
  t507 = extract<47:40>(v2058)
  t508 = extract<39:32>(v2058)
  t509 = extract<31:24>(v2058)
  t510 = extract<23:16>(v2058)
  t511 = extract<15:8>(v2058)
  t512 = extract<63:56>(v2053)
  t513 = extract<55:48>(v2053)
  t514 = extract<47:40>(v2053)
  t515 = extract<39:32>(v2053)
  t516 = extract<31:24>(v2053)
  t517 = extract<23:16>(v2053)
  t518 = extract<15:8>(v2053)
  t519 = extract<63:56>(v2057)
  t520 = extract<55:48>(v2057)
  t521 = extract<47:40>(v2057)
  t522 = extract<39:32>(v2057)
  t523 = extract<31:24>(v2057)
  t524 = extract<23:16>(v2057)
  t525 = extract<15:8>(v2057)
  t526 = extract<31:0>(v2792)
  t527 = (v2798 & 0xffffff)
  t528 = extract<31:0>((0x1c + v2792))
  t529 = (v2809 & 0xffffff)
  t530 = extract<63:56>(v2792)
  t531 = extract<55:48>(v2792)
  t532 = extract<47:40>(v2792)
  t533 = extract<39:32>(v2792)
  t534 = extract<31:24>(v2792)
  t535 = extract<23:16>(v2792)
  t536 = extract<15:8>(v2792)
  t537 = extract<63:56>(v2837)
  t538 = extract<55:48>(v2837)
  t539 = extract<47:40>(v2837)
  t540 = extract<39:32>(v2837)
  t541 = extract<31:24>(v2837)
  t542 = extract<23:16>(v2837)
  t543 = extract<15:8>(v2837)
  t544 = extract<31:0>(v2837)
  t545 = (v2855 & 0xffffff)
  t546 = (v2812 - v2801)
  t547 = (v2874 + zext<?>(v2868))
  t548 = (v2877 & 0xffffff)
  t549 = extract<63:56>(v2910)
  t550 = extract<55:48>(v2910)
  t551 = extract<47:40>(v2910)
  t552 = extract<39:32>(v2910)
  t553 = extract<31:24>(v2910)
  t554 = extract<23:16>(v2910)
  t555 = extract<15:8>(v2910)
  t556 = (v2888 - v2858)
  t557 = extract<31:0>(v2910)
  t558 = (extract<15:0>(v2910) + zext<?>(v2930))
  t559 = zext<?>(v2947)
  t560 = extract<63:56>(v3075)
  t561 = extract<55:48>(v3075)
  t562 = extract<47:40>(v3075)
  t563 = extract<39:32>(v3075)
  t564 = extract<31:24>(v3075)
  t565 = extract<23:16>(v3075)
  t566 = extract<15:8>(v3075)
  t567 = extract<63:56>(v3094)
  t568 = extract<55:48>(v3094)
  t569 = extract<47:40>(v3094)
  t570 = extract<39:32>(v3094)
  t571 = extract<31:24>(v3094)
  t572 = extract<23:16>(v3094)
  t573 = extract<15:8>(v3094)
  t574 = extract<63:56>(v3154)
  t575 = extract<55:48>(v3154)
  t576 = extract<47:40>(v3154)
  t577 = extract<39:32>(v3154)
  t578 = extract<31:24>(v3154)
  t579 = extract<23:16>(v3154)
  t580 = extract<15:8>(v3154)
  t581 = extract<63:56>(v3167)
  t582 = extract<55:48>(v3167)
  t583 = extract<47:40>(v3167)
  t584 = extract<39:32>(v3167)
  t585 = extract<31:24>(v3167)
  t586 = extract<23:16>(v3167)
  t587 = extract<15:8>(v3167)
  t588 = extract<63:56>(v3193)
  t589 = extract<55:48>(v3193)
  t590 = extract<47:40>(v3193)
  t591 = extract<39:32>(v3193)
  t592 = extract<31:24>(v3193)
  t593 = extract<23:16>(v3193)
  t594 = extract<15:8>(v3193)
  t595 = extract<63:56>(v3219)
  t596 = extract<55:48>(v3219)
  t597 = extract<47:40>(v3219)
  t598 = extract<39:32>(v3219)
  t599 = extract<31:24>(v3219)
  t600 = extract<23:16>(v3219)
  t601 = extract<15:8>(v3219)
  t602 = extract<63:56>(v3245)
  t603 = extract<55:48>(v3245)
  t604 = extract<47:40>(v3245)
  t605 = extract<39:32>(v3245)
  t606 = extract<31:24>(v3245)
  t607 = extract<23:16>(v3245)
  t608 = extract<15:8>(v3245)
  t609 = extract<63:56>(v3258)
  t610 = extract<55:48>(v3258)
  t611 = extract<47:40>(v3258)
  t612 = extract<39:32>(v3258)
  t613 = extract<31:24>(v3258)
  t614 = extract<23:16>(v3258)
  t615 = extract<15:8>(v3258)
  t616 = extract<63:56>(v3360)
  t617 = extract<55:48>(v3360)
  t618 = extract<47:40>(v3360)
  t619 = extract<39:32>(v3360)
  t620 = extract<31:24>(v3360)
  t621 = extract<23:16>(v3360)
  t622 = extract<15:8>(v3360)
  t623 = extract<31:0>((0x20 + v3720))
  t624 = (v3722 & 0xffffff)
  t625 = (v3725 - 0x20)
  t626 = (extract<31:0>(v3750) + extract<31:0>(v3748))
  t627 = (v3752 & 0xffffff)
  t628 = (extract<31:0>(v3791) & extract<31:0>(v3748))
  t629 = (v3793 + extract<31:0>(v2910))
  t630 = extract<31:0>(v3851)
  t631 = (v3881 & 0xfff)
  t632 = (v3860 & 0xfff)
  t633 = (extract<31:0>(v3851) >> 0xc)
  t634 = (v3912 & 0xfff)
  t635 = (0xfff & v3912)
  t636 = (v3912 << 0xc)
  t637 = (v4024 | v3902)
  t638 = extract<31:0>(v4040)
  t639 = (v4042 >> 0x18)
  t640 = (v4032 & 0xffffff)
  t641 = extract<7:0>(v4045)
  t642 = zext<?>(v4199)
  t643 = (v4200 << 0x18)
  t644 = (v4191 | v4203)
  t645 = extract<31:24>(v4211)
  t646 = extract<23:16>(v4211)
  t647 = extract<15:8>(v4211)
  t648 = extract<31:0>(v4437)
  t649 = (v4443 & 0x1fffff)
  t650 = extract<31:0>((v4402 + v4437))
  t651 = (v4454 & 0x1fffff)
  t652 = extract<31:0>(v4476)
  t653 = (v4483 & 0x1fffff)
  t654 = (v4446 - v4457)
  t655 = (extract<31:0>(v4467) + extract<31:0>(v4509))
  t656 = (extract<31:0>(v4476) + v4511)
  t657 = (v4520 & 0x1fffff)
  t658 = extract<31:0>(v4566)
  t659 = (v4573 & 0x1fffff)
  t660 = (v4486 - v4547)
  t661 = (v4511 & 0x1fffff)
  t662 = extract<31:0>(v4615)
  t663 = (v4617 & extract<31:0>(v4509))
  t664 = (v4620 | extract<31:0>(v4599))
  t665 = (v4628 + extract<31:0>(v4557))
  t666 = (extract<31:0>(v4566) + v4636)
  t667 = (extract<31:0>(v4686) ^ extract<31:0>(v4679))
  t668 = (v4645 & 0x1fffff)
  t669 = (v4576 - v4703)
  t670 = (v4636 & 0x1fffff)
  t671 = (((((v4740 == 1) ? 0x1 : 0x0) & ((((~(v4593) & ~(v4597)) == 1) ? 0x1 : 0x0) | (((v4613 == 1) ? 0x1 : 0x0) & (((~(v4503) & ~(v4507)) == 1) ? 0x1 : 0x0)))) | (((~(v4713) & ~(v4717)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4693))
  t672 = zext<?>(v4765)
  t673 = extract<63:56>(v4779)
  t674 = extract<55:48>(v4779)
  t675 = extract<47:40>(v4779)
  t676 = extract<39:32>(v4779)
  t677 = extract<31:24>(v4779)
  t678 = extract<23:16>(v4779)
  t679 = extract<15:8>(v4779)
  t680 = (v5047 - v5054)
  t681 = (extract<31:0>(v5066) & extract<31:0>(v4996))
  t682 = extract<63:56>(v5069)
  t683 = extract<55:48>(v5069)
  t684 = extract<47:40>(v5069)
  t685 = extract<39:32>(v5069)
  t686 = extract<31:24>(v5068)
  t687 = extract<23:16>(v5068)
  t688 = extract<15:8>(v5068)
  t689 = extract<63:56>(v5476)
  t690 = extract<55:48>(v5476)
  t691 = extract<47:40>(v5476)
  t692 = extract<39:32>(v5476)
  t693 = extract<31:24>(v5476)
  t694 = extract<23:16>(v5476)
  t695 = extract<15:8>(v5476)
  t696 = (v5571 - v5578)
  t697 = (extract<31:0>(v5590) & extract<31:0>(v5518))
  t698 = extract<63:56>(v5593)
  t699 = extract<55:48>(v5593)
  t700 = extract<47:40>(v5593)
  t701 = extract<39:32>(v5593)
  t702 = extract<31:24>(v5592)
  t703 = extract<23:16>(v5592)
  t704 = extract<15:8>(v5592)
  t705 = (extract<31:0>(v5921) & 0x1)
  t706 = extract<63:56>(v5924)
  t707 = extract<55:48>(v5924)
  t708 = extract<47:40>(v5924)
  t709 = extract<39:32>(v5924)
  t710 = extract<31:24>(v5923)
  t711 = extract<23:16>(v5923)
  t712 = extract<15:8>(v5923)
  t713 = (extract<31:0>(v6430) | v5068)
  t714 = extract<63:56>(v6490)
  t715 = extract<55:48>(v6490)
  t716 = extract<47:40>(v6490)
  t717 = extract<39:32>(v6490)
  t718 = extract<31:24>(v6490)
  t719 = extract<23:16>(v6490)
  t720 = extract<15:8>(v6490)
  t721 = extract<31:0>(v6660)
  t722 = (v6662 & 0x3c770)
  t723 = (v6665 + v6665)
  t724 = extract<31:0>((v6660 + v6658))
  t725 = (v6682 & 0x1fffff)
  t726 = -(v6673)
  t727 = extract<31:0>((v6660 + v6696))
  t728 = (v6704 + 0x3c770)
  t729 = (v6707 & 0x1fffff)
  t730 = (extract<31:0>(v6735) & 0xd2a14)
  t731 = (v6687 - 0x3c770)
  t732 = (v6716 - v6687)
  t733 = (extract<31:0>(v6726) + extract<31:0>(v6765))
  t734 = extract<31:0>(v6765)
  t735 = extract<31:0>((v6785 + v6800))
  t736 = (v6802 - v6742)
  t737 = (v6807 - extract<31:0>(v6782))
  t738 = (v6802 & 0x1fffff)
  t739 = (v6816 & 0x1fffff)
  t740 = (extract<31:0>(v6868) & 0x3dc5b)
  t741 = (v6843 - 0x16950a)
  t742 = (v6784 & 0x1fffff)
  t743 = extract<31:0>(v6914)
  t744 = (v6916 & extract<31:0>(v6765))
  t745 = (v6919 | extract<31:0>(v6898))
  t746 = extract<31:0>(v6782)
  t747 = (v6742 | extract<31:0>(v6782))
  t748 = -(v6945)
  t749 = (v6953 & 0x1fffff)
  t750 = extract<31:0>(v6976)
  t751 = (v6978 & v6935)
  t752 = (v6851 - v6843)
  t753 = (v6927 + extract<31:0>(v6861))
  t754 = (v6981 | extract<31:0>(v7004))
  t755 = extract<31:0>((v7007 + v7032))
  t756 = (v7034 & 0x1fffff)
  t757 = (v7034 - v6875)
  t758 = (v7049 - v7024)
  t759 = (0x1fffff & v7058)
  t760 = extract<31:24>(v7067)
  t761 = extract<23:16>(v7067)
  t762 = extract<15:8>(v7067)
  t763 = (extract<31:0>(v7107) ^ extract<31:0>(v7100))
  t764 = (v7041 - 0x11ee2d)
  t765 = (v7006 & 0x1fffff)
  t766 = (v7067 - v7041)
  t767 = (v7024 + v6875)
  t768 = (((((v7207 == 1) ? 0x1 : 0x0) & ((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) | (((v6974 == 1) ? 0x1 : 0x0) & v6942))) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)) ^ (((((v7151 == 1) ? 0x1 : 0x0) & (((v6892 == 1) ? 0x1 : 0x0) | (((v6912 == 1) ? 0x1 : 0x0) & v6797))) | ((v7124 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7114)))
  t769 = zext<?>(v7263)
  t770 = extract<63:56>(v7298)
  t771 = extract<55:48>(v7298)
  t772 = extract<47:40>(v7298)
  t773 = extract<39:32>(v7298)
  t774 = extract<31:24>(v7298)
  t775 = extract<23:16>(v7298)
  t776 = extract<15:8>(v7298)
  t777 = extract<63:56>(v7288)
  t778 = extract<55:48>(v7288)
  t779 = extract<47:40>(v7288)
  t780 = extract<39:32>(v7288)
  t781 = extract<31:24>(v7288)
  t782 = extract<23:16>(v7288)
  t783 = extract<15:8>(v7288)
  t784 = extract<63:56>((v3245 - v7356))
  t785 = extract<55:48>((v3245 - v7356))
  t786 = extract<47:40>((v3245 - v7356))
  t787 = extract<39:32>((v3245 - v7356))
  t788 = extract<31:24>((v3245 - v7356))
  t789 = extract<23:16>((v3245 - v7356))
  t790 = extract<15:8>((v3245 - v7356))
  t791 = (v3245 - v7356)
  t792 = extract<63:56>(v7377)
  t793 = extract<55:48>(v7377)
  t794 = extract<47:40>(v7377)
  t795 = extract<39:32>(v7377)
  t796 = extract<31:24>(v7377)
  t797 = extract<23:16>(v7377)
  t798 = extract<15:8>(v7377)
  t799 = extract<63:56>(v7587)
  t800 = extract<55:48>(v7587)
  t801 = extract<47:40>(v7587)
  t802 = extract<39:32>(v7587)
  t803 = extract<31:24>(v7587)
  t804 = extract<23:16>(v7587)
  t805 = extract<15:8>(v7587)
  t806 = extract<63:56>(v7677)
  t807 = extract<55:48>(v7677)
  t808 = extract<47:40>(v7677)
  t809 = extract<39:32>(v7677)
  t810 = extract<31:24>(v7677)
  t811 = extract<23:16>(v7677)
  t812 = extract<15:8>(v7677)
  t813 = extract<63:56>(v7856)
  t814 = extract<55:48>(v7856)
  t815 = extract<47:40>(v7856)
  t816 = extract<39:32>(v7856)
  t817 = extract<31:24>(v7856)
  t818 = extract<23:16>(v7856)
  t819 = extract<15:8>(v7856)
  t820 = extract<63:56>(v7912)
  t821 = extract<55:48>(v7912)
  t822 = extract<47:40>(v7912)
  t823 = extract<39:32>(v7912)
  t824 = extract<31:24>(v7912)
  t825 = extract<23:16>(v7912)
  t826 = extract<15:8>(v7912)
  t827 = extract<63:56>(v8007)
  t828 = extract<55:48>(v8007)
  t829 = extract<47:40>(v8007)
  t830 = extract<39:32>(v8007)
  t831 = extract<31:24>(v8007)
  t832 = extract<23:16>(v8007)
  t833 = extract<15:8>(v8007)
  t834 = extract<63:56>(v8038)
  t835 = extract<55:48>(v8038)
  t836 = extract<47:40>(v8038)
  t837 = extract<39:32>(v8038)
  t838 = extract<31:24>(v8038)
  t839 = extract<23:16>(v8038)
  t840 = extract<15:8>(v8038)
  t841 = extract<63:56>(v8092)
  t842 = extract<55:48>(v8092)
  t843 = extract<47:40>(v8092)
  t844 = extract<39:32>(v8092)
  t845 = extract<31:24>(v8092)
  t846 = extract<23:16>(v8092)
  t847 = extract<15:8>(v8092)
  t848 = extract<63:56>(v8225)
  t849 = extract<55:48>(v8225)
  t850 = extract<47:40>(v8225)
  t851 = extract<39:32>(v8225)
  t852 = extract<31:24>(v8225)
  t853 = extract<23:16>(v8225)
  t854 = extract<15:8>(v8225)
  t855 = extract<63:56>(v8229)
  t856 = extract<55:48>(v8229)
  t857 = extract<47:40>(v8229)
  t858 = extract<39:32>(v8229)
  t859 = extract<31:24>(v8229)
  t860 = extract<23:16>(v8229)
  t861 = extract<15:8>(v8229)
  t862 = extract<63:56>(v8245)
  t863 = extract<55:48>(v8245)
  t864 = extract<47:40>(v8245)
  t865 = extract<39:32>(v8245)
  t866 = extract<31:24>(v8245)
  t867 = extract<23:16>(v8245)
  t868 = extract<15:8>(v8245)
  t869 = extract<63:56>(v8203)
  t870 = extract<55:48>(v8203)
  t871 = extract<47:40>(v8203)
  t872 = extract<39:32>(v8203)
  t873 = extract<31:24>(v8203)
  t874 = extract<23:16>(v8203)
  t875 = extract<15:8>(v8203)
  t876 = extract<63:56>(v8237)
  t877 = extract<55:48>(v8237)
  t878 = extract<47:40>(v8237)
  t879 = extract<39:32>(v8237)
  t880 = extract<31:24>(v8237)
  t881 = extract<23:16>(v8237)
  t882 = extract<15:8>(v8237)
  t883 = extract<7:0>(v8482)
  t884 = (0x2 * extract<7:0>(v8482))
  t885 = (0x3 * extract<7:0>(v8482))
  t886 = (0x4 * extract<7:0>(v8482))
  t887 = (0x5 * extract<7:0>(v8482))
  t888 = (0x6 * extract<7:0>(v8482))
  t889 = (0x7 * extract<7:0>(v8482))
  t890 = (0x8 * extract<7:0>(v8482))
  t891 = (0x9 * extract<7:0>(v8482))
  t892 = (0xa * extract<7:0>(v8482))
  t893 = (0xb * extract<7:0>(v8482))
  t894 = (0xc * extract<7:0>(v8482))
  t895 = (0xd * extract<7:0>(v8482))
  t896 = (0xe * extract<7:0>(v8482))
  t897 = (0xf * extract<7:0>(v8482))
  t898 = (0x10 * extract<7:0>(v8482))
  t899 = (0x11 * extract<7:0>(v8482))
  t900 = (0x12 * extract<7:0>(v8482))
  t901 = (0x13 * extract<7:0>(v8482))
  t902 = (0x14 * extract<7:0>(v8482))
  t903 = (0x15 * extract<7:0>(v8482))
  t904 = (0x16 * extract<7:0>(v8482))
  t905 = (0x17 * extract<7:0>(v8482))
  t906 = (0x18 * extract<7:0>(v8482))
  t907 = (0x19 * extract<7:0>(v8482))
  t908 = (0x1a * extract<7:0>(v8482))
  t909 = (0x1b * extract<7:0>(v8482))
  t910 = (0x1c * extract<7:0>(v8482))
  t911 = (0x1d * extract<7:0>(v8482))
  t912 = (0x1e * extract<7:0>(v8482))
  t913 = (0x1f * extract<7:0>(v8482))
  t914 = (0x20 * extract<7:0>(v8482))
  t915 = (0x21 * extract<7:0>(v8482))
  t916 = (0x22 * extract<7:0>(v8482))
  t917 = (0x23 * extract<7:0>(v8482))
  t918 = (0x24 * extract<7:0>(v8482))
  t919 = (0x25 * extract<7:0>(v8482))
  t920 = (0x26 * extract<7:0>(v8482))
  t921 = (0x27 * extract<7:0>(v8482))
  t922 = (0x28 * extract<7:0>(v8482))
  t923 = (0x29 * extract<7:0>(v8482))
  t924 = (0x2a * extract<7:0>(v8482))
  t925 = (0x2b * extract<7:0>(v8482))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815cd546: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e8bad6: mov rbp, rsp
    rbp = v2770;

    // 0x180e8bae0: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180e8bae5: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180e8baf2: mov eax, ecx
    rax = t1;

    // 0x180e8baf4: and eax, ebx
    rax = t2;

    // 0x180e8baf6: lea r9d, [rcx + 0x1c]
    r9 = t3;

    // 0x180e8bafa: and r9d, ebx
    r9 = t4;

    // 0x180e8bafd: mov rsi, r12
    rsi = v2673;

    // 0x180e8bb00: mov rdx, rcx
    rdx = v2792;

    // 0x180e8bb03: mov rdi, rcx
    rdi = v2792;

    // 0x180e8bb0a: shr rdx, 0x18
    rdx = t5;

    // 0x180e8bb12: mov ecx, edx
    rcx = t6;

    // 0x180e8bb14: and ecx, ebx
    rcx = t7;

    // 0x180e8bb19: mov eax, edx
    rax = t8;

    // 0x180e8bb1b: adc eax, 0
    rax = t9;

    // 0x180e8bb1e: mov edx, eax
    rdx = t9;

    // 0x180e8bb20: and edx, ebx
    rdx = t10;

    // 0x180e8bb22: shl rax, 0x18
    rax = t11;

    // 0x180e8bb26: or r9, rax
    r9 = t12;

    // 0x180e8bb29: shr rdi, 0x30
    rdi = t13;

    // 0x180e8bb33: mov eax, edi
    rax = t14;

    // 0x180e8bb35: adc ax, 0
    rax = t15;

    // 0x180e8bb39: movzx eax, ax
    rax = t16;

    // 0x180e8bb3c: shl rax, 0x30
    rax = t17;

    // 0x180e8bb4a: and r9, rcx
    r9 = t18;

    // 0x180e8bb4d: or r9, rax
    r9 = t19;

    // 0x180e8bb83: sub r12, r9
    r12 = t20;

    // 0x180e8bb9e: add rax, qword ptr [rsi + 0xf0]
    rax = t21;

    // 0x180e8bbac: imul r12, rcx
    r12 = v3036;

    // 0x180e8bbb4: mov rax, qword ptr [rsi + 0x170]
    rax = v2411;

    // 0x180e8bbd0: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x180e8bbda: mov rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x180e8bbe5: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x180e8bbed: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x180e8bc09: mov rax, qword ptr [rsi + 0xa0]
    rax = v2055;

    // 0x180e8bc14: mov rax, qword ptr [rsi + 0xc0]
    rax = v2398;

    // 0x180e8bc1f: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x180e8bc35: mov rax, qword ptr [rsi + 0x120]
    rax = v2058;

    // 0x180e8bc43: mov rax, qword ptr [rsi + 0x138]
    rax = v2053;

    // 0x180e8bc5c: mov r8, qword ptr [rsi + 0xb8]
    r8 = v2054;

    // 0x180e8bc6a: mov r12, rcx
    r12 = v3124;

    // 0x180e8bca4: add r8, rsi
    r8 = t22;

    // 0x180e8bd66: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3094;

    // 0x180e8bd6e: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x180e8bd72: lea r9d, [rax + 0x20]
    r9 = t23;

    // 0x180e8bd76: and r9d, edx
    r9 = t24;

    // 0x180e8bd7f: setb al
    rax = t25;

    // 0x180e8bd82: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2837;

    // 0x180e8bd86: add edx, eax
    rdx = t26;

    // 0x180e8bd88: mov rcx, rdx
    rcx = v3753;

    // 0x180e8bd8b: shl rcx, 0x18
    rcx = t27;

    // 0x180e8bd8f: or r9, rcx
    r9 = t28;

    // 0x180e8bd9a: sete cl
    rcx = t29;

    // 0x180e8bd9d: and ecx, eax
    rcx = t30;

    // 0x180e8bd9f: add ecx, dword ptr [rbp - 8]
    rcx = t31;

    // 0x180e8bdac: and r9, rax
    r9 = t32;

    // 0x180e8bdaf: shl rcx, 0x30
    rcx = t33;

    // 0x180e8bdb3: or r9, rcx
    r9 = t34;

    // 0x180e8bdbd: sub r13, r9
    r13 = t35;

    // 0x180e8bdc0: imul r13, qword ptr [rbp - 0x20]
    r13 = v3835;

    // 0x180e8bdcc: mov r15, qword ptr [rbp - 0x68]
    r15 = v3219;

    // 0x180e8bdd3: lea r11d, [rsi + r15]
    r11 = t36;

    // 0x180e8bdd7: mov r8d, r11d
    r8 = t36;

    // 0x180e8bdda: sub r11d, edi
    r11 = t36;

    // 0x180e8bddd: sub r11d, edi
    r11 = t36;

    // 0x180e8bde0: mov r10d, r15d
    r10 = t37;

    // 0x180e8bde8: and r10d, eax
    r10 = t38;

    // 0x180e8bdeb: and r8d, eax
    r8 = t39;

    // 0x180e8bdee: and r11d, eax
    r11 = t40;

    // 0x180e8bdf6: shr r15d, 0xc
    r15 = t41;

    // 0x180e8be01: lea eax, [r14 + r15]
    rax = t41;

    // 0x180e8be05: and r15d, ecx
    r15 = t42;

    // 0x180e8be21: add eax, ebx
    rax = t41;

    // 0x180e8be23: mov r12d, eax
    r12 = t41;

    // 0x180e8be26: and r12d, ecx
    r12 = t43;

    // 0x180e8be29: sub eax, edx
    rax = t41;

    // 0x180e8be2b: sub eax, r10d
    rax = t41;

    // 0x180e8be2e: and ecx, eax
    rcx = t44;

    // 0x180e8be30: shl eax, 0xc
    rax = t45;

    // 0x180e8be33: or eax, r11d
    rax = t46;

    // 0x180e8be36: mov r8, qword ptr [rbp - 0x68]
    r8 = v3219;

    // 0x180e8be3a: mov r11d, r8d
    r11 = t47;

    // 0x180e8be3d: shr r11d, 0x18
    r11 = t48;

    // 0x180e8be4b: seta r8b
    r8 = t49;

    // 0x180e8be67: seta r8b
    r8 = t49;

    // 0x180e8be82: add sil, r11b
    rsi = t50;

    // 0x180e8be85: add sil, bl
    rsi = t50;

    // 0x180e8be88: sub sil, r10b
    rsi = t50;

    // 0x180e8be90: and eax, ecx
    rax = t51;

    // 0x180e8be92: movzx edx, sil
    rdx = t52;

    // 0x180e8be96: shl edx, 0x18
    rdx = t53;

    // 0x180e8be99: or eax, edx
    rax = t54;

    // 0x180e8beac: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x180e8becf: mov rdi, rdx
    rdi = v4275;

    // 0x180e8bee3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3206;

    // 0x180e8bee7: mov rcx, rdx
    rcx = v4299;

    // 0x180e8bf4d: mov rax, qword ptr [rax + r8]
    rax = t55;

    // 0x180e8bf76: imul r9, qword ptr [rbp - 0x20]
    r9 = v4425;

    // 0x180e8bf7b: imul rcx, qword ptr [rbp - 0x40]
    rcx = t56;

    // 0x180e8bf85: mov r8d, ecx
    r8 = t57;

    // 0x180e8bf88: and r8d, esi
    r8 = t58;

    // 0x180e8bf8b: lea edx, [rax + rcx]
    rdx = t59;

    // 0x180e8bf8e: and edx, esi
    rdx = t60;

    // 0x180e8bf90: mov r11, rax
    r11 = v4402;

    // 0x180e8bf93: shr r11, 0x15
    r11 = t61;

    // 0x180e8bf97: mov r14, rcx
    r14 = v4437;

    // 0x180e8bf9a: shr r14, 0x15
    r14 = t62;

    // 0x180e8bf9e: mov r10d, r14d
    r10 = t63;

    // 0x180e8bfa1: and r10d, esi
    r10 = t64;

    // 0x180e8bfa9: seta bl
    rbx = t65;

    // 0x180e8bfac: add r11d, ebx
    r11 = t66;

    // 0x180e8bfaf: add r14d, r11d
    r14 = t67;

    // 0x180e8bfb2: mov r13d, r14d
    r13 = t67;

    // 0x180e8bfb5: shl r14, 0x15
    r14 = t68;

    // 0x180e8bfb9: or rdx, r14
    rdx = t69;

    // 0x180e8bfc2: and r13d, r8d
    r13 = t70;

    // 0x180e8bfc5: mov rsi, rax
    rsi = v4402;

    // 0x180e8bfc8: shr rsi, 0x2a
    rsi = t71;

    // 0x180e8bfcc: mov r12, rcx
    r12 = v4437;

    // 0x180e8bfcf: shr r12, 0x2a
    r12 = t72;

    // 0x180e8bfd3: mov r14d, r12d
    r14 = t73;

    // 0x180e8bfd6: and r14d, r8d
    r14 = t74;

    // 0x180e8bfdf: seta r8b
    r8 = t75;

    // 0x180e8bfed: sete r10b
    r10 = t76;

    // 0x180e8bff1: mov r11d, r10d
    r11 = t77;

    // 0x180e8bff4: and r11d, ebx
    r11 = t78;

    // 0x180e8bff7: or r11d, r8d
    r11 = t79;

    // 0x180e8bffa: add r11d, esi
    r11 = t80;

    // 0x180e8bffd: add r12d, r11d
    r12 = t81;

    // 0x180e8c000: mov esi, r12d
    rsi = t81;

    // 0x180e8c003: shl r12, 0x2a
    r12 = t82;

    // 0x180e8c011: and rdx, r13
    rdx = t83;

    // 0x180e8c014: or rdx, r12
    rdx = t84;

    // 0x180e8c017: shr rax, 0x3f
    rax = t85;

    // 0x180e8c01b: shr rcx, 0x3f
    rcx = t86;

    // 0x180e8c01f: xor ecx, eax
    rcx = t87;

    // 0x180e8c026: and esi, eax
    rsi = t88;

    // 0x180e8c02b: seta al
    rax = t89;

    // 0x180e8c02e: and r10b, bl
    r10 = t90;

    // 0x180e8c031: or r8b, r10b
    r8 = t91;

    // 0x180e8c03b: sete bl
    rbx = t92;

    // 0x180e8c03e: and bl, r8b
    rbx = t93;

    // 0x180e8c041: or bl, al
    rbx = t94;

    // 0x180e8c043: xor bl, cl
    rbx = t95;

    // 0x180e8c045: movzx eax, bl
    rax = t96;

    // 0x180e8c048: shl rax, 0x3f
    rax = t97;

    // 0x180e8c04c: btr rdx, 0x3f
    rdx = t98;

    // 0x180e8c051: or rdx, rax
    rdx = t99;

    // 0x180e8c05e: mov r11, rdx
    r11 = v4779;

    // 0x180e8c061: xor r11, r10
    r11 = t100;

    // 0x180e8c064: imul r11, r10
    r11 = t101;

    // 0x180e8c068: mov rcx, r11
    rcx = v4797;

    // 0x180e8c06b: shr rcx, 0x3c
    rcx = t102;

    // 0x180e8c06f: mov r8, r11
    r8 = v4797;

    // 0x180e8c072: shr r8, 0x20
    r8 = t103;

    // 0x180e8c076: shr r8, cl
    r8 = t104;

    // 0x180e8c083: mov rbx, rdx
    rbx = v4779;

    // 0x180e8c086: xor rbx, rax
    rbx = t105;

    // 0x180e8c089: imul rbx, rax
    rbx = t106;

    // 0x180e8c08d: mov rcx, rbx
    rcx = v4837;

    // 0x180e8c090: shr rcx, 0x3c
    rcx = t107;

    // 0x180e8c094: mov rsi, rbx
    rsi = v4837;

    // 0x180e8c097: shr rsi, 0x20
    rsi = t108;

    // 0x180e8c09b: shr rsi, cl
    rsi = t109;

    // 0x180e8c09e: xor r8, r11
    r8 = t110;

    // 0x180e8c0a1: imul r8, r10
    r8 = t111;

    // 0x180e8c0a5: xor rsi, rbx
    rsi = t112;

    // 0x180e8c0a8: imul rsi, rax
    rsi = t113;

    // 0x180e8c0ac: xor r8, rsi
    r8 = t114;

    // 0x180e8c0b9: xor rax, r8
    rax = t115;

    // 0x180e8c0c6: mov r10, rdx
    r10 = v4779;

    // 0x180e8c0cd: xor r10, r8
    r10 = t116;

    // 0x180e8c0d0: imul r10, r8
    r10 = t117;

    // 0x180e8c0d4: mov rcx, r10
    rcx = v4926;

    // 0x180e8c0d7: shr rcx, 0x3c
    rcx = t118;

    // 0x180e8c0db: mov r11, r10
    r11 = v4926;

    // 0x180e8c0de: shr r11, 0x20
    r11 = t119;

    // 0x180e8c0e2: shr r11, cl
    r11 = t120;

    // 0x180e8c0e5: xor r11, r10
    r11 = t121;

    // 0x180e8c0e8: imul r11, r8
    r11 = t122;

    // 0x180e8c0ec: xor r11, rsi
    r11 = t123;

    // 0x180e8c0f9: xor rcx, r11
    rcx = t124;

    // 0x180e8c0fe: or rcx, rax
    rcx = t125;

    // 0x180e8c101: sete bl
    rbx = t126;

    // 0x180e8c10e: xor rdx, rax
    rdx = t127;

    // 0x180e8c111: imul rdx, rax
    rdx = t128;

    // 0x180e8c115: mov rcx, rdx
    rcx = v5007;

    // 0x180e8c118: shr rcx, 0x3c
    rcx = t129;

    // 0x180e8c11c: mov r11, rdx
    r11 = v5007;

    // 0x180e8c11f: shr r11, 0x20
    r11 = t130;

    // 0x180e8c123: shr r11, cl
    r11 = t131;

    // 0x180e8c126: xor r11, rdx
    r11 = t132;

    // 0x180e8c129: imul r11, rax
    r11 = t133;

    // 0x180e8c12d: xor r11, rsi
    r11 = t134;

    // 0x180e8c142: sete al
    rax = t135;

    // 0x180e8c145: and eax, ebx
    rax = t136;

    // 0x180e8c155: mov rcx, qword ptr [rbp - 8]
    rcx = v4360;

    // 0x180e8c159: imul rcx, rax
    rcx = t137;

    // 0x180e8c163: add rdi, rcx
    rdi = t138;

    // 0x180e8c175: add r15, rdi
    r15 = v5135;

    // 0x180e8c182: mov rdi, qword ptr [rax + r15]
    rdi = t55;

    // 0x180e8c194: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x180e8c1b6: mov r14, qword ptr [rbp - 0x20]
    r14 = v3021;

    // 0x180e8c1ba: imul rcx, r14
    rcx = v5201;

    // 0x180e8c1d9: mov r9, qword ptr [rbp - 0x60]
    r9 = v2792;

    // 0x180e8c1dd: mov rdi, r9
    rdi = v5238;

    // 0x180e8c1e0: xor rdi, rax
    rdi = t139;

    // 0x180e8c1e3: imul rdi, rax
    rdi = t140;

    // 0x180e8c1e7: mov rcx, rdi
    rcx = v5249;

    // 0x180e8c1ea: shr rcx, 0x3c
    rcx = t141;

    // 0x180e8c1ee: mov r11, rdi
    r11 = v5249;

    // 0x180e8c1f1: shr r11, 0x20
    r11 = t142;

    // 0x180e8c1f5: shr r11, cl
    r11 = t143;

    // 0x180e8c202: mov r8, r9
    r8 = v5238;

    // 0x180e8c205: mov rbx, r9
    rbx = v5238;

    // 0x180e8c208: xor r8, rdx
    r8 = t144;

    // 0x180e8c20b: imul r8, rdx
    r8 = t145;

    // 0x180e8c20f: mov rcx, r8
    rcx = v5291;

    // 0x180e8c212: shr rcx, 0x3c
    rcx = t146;

    // 0x180e8c216: mov r9, r8
    r9 = v5291;

    // 0x180e8c219: shr r9, 0x20
    r9 = t147;

    // 0x180e8c21d: shr r9, cl
    r9 = t148;

    // 0x180e8c220: xor r11, rdi
    r11 = t149;

    // 0x180e8c223: imul r11, rax
    r11 = t150;

    // 0x180e8c227: xor r9, r8
    r9 = t151;

    // 0x180e8c22a: imul r9, rdx
    r9 = t152;

    // 0x180e8c238: mov rdi, rbx
    rdi = v5282;

    // 0x180e8c23b: xor rdi, rdx
    rdi = t153;

    // 0x180e8c23e: imul rdi, rdx
    rdi = t154;

    // 0x180e8c242: mov rcx, rdi
    rcx = v5353;

    // 0x180e8c245: shr rcx, 0x3c
    rcx = t155;

    // 0x180e8c249: mov rax, rdi
    rax = v5353;

    // 0x180e8c24c: shr rax, 0x20
    rax = t156;

    // 0x180e8c250: shr rax, cl
    rax = t157;

    // 0x180e8c253: xor rax, rdi
    rax = t158;

    // 0x180e8c256: imul rax, rdx
    rax = t159;

    // 0x180e8c25a: xor rax, r9
    rax = t160;

    // 0x180e8c267: mov rdi, rbx
    rdi = v5282;

    // 0x180e8c26a: xor rdi, rdx
    rdi = t161;

    // 0x180e8c26d: imul rdi, rdx
    rdi = t162;

    // 0x180e8c271: mov rcx, rdi
    rcx = v5411;

    // 0x180e8c274: shr rcx, 0x3c
    rcx = t163;

    // 0x180e8c278: mov r8, rdi
    r8 = v5411;

    // 0x180e8c27b: shr r8, 0x20
    r8 = t164;

    // 0x180e8c27f: shr r8, cl
    r8 = t165;

    // 0x180e8c28c: xor rcx, rax
    rcx = t166;

    // 0x180e8c28f: xor r8, rdi
    r8 = t167;

    // 0x180e8c292: imul r8, rdx
    r8 = t168;

    // 0x180e8c296: xor r8, r9
    r8 = t169;

    // 0x180e8c2a3: xor rdx, r8
    rdx = t170;

    // 0x180e8c2a6: xor r11, r9
    r11 = t171;

    // 0x180e8c2ba: add rax, r11
    rax = t172;

    // 0x180e8c2bf: or rdx, rcx
    rdx = t173;

    // 0x180e8c2c2: sete dil
    rdi = t174;

    // 0x180e8c2d0: mov r8, rbx
    r8 = v5282;

    // 0x180e8c2d3: xor r8, rdx
    r8 = t175;

    // 0x180e8c2d6: imul r8, rdx
    r8 = t176;

    // 0x180e8c2da: mov rcx, r8
    rcx = v5531;

    // 0x180e8c2dd: shr rcx, 0x3c
    rcx = t177;

    // 0x180e8c2e1: mov r11, r8
    r11 = v5531;

    // 0x180e8c2e4: shr r11, 0x20
    r11 = t178;

    // 0x180e8c2e8: shr r11, cl
    r11 = t179;

    // 0x180e8c2eb: xor r11, r8
    r11 = t180;

    // 0x180e8c2ee: imul r11, rdx
    r11 = t181;

    // 0x180e8c2f2: xor r11, r9
    r11 = t182;

    // 0x180e8c307: sete cl
    rcx = t183;

    // 0x180e8c30a: and ecx, edi
    rcx = t184;

    // 0x180e8c30c: mov r15, rcx
    r15 = v5593;

    // 0x180e8c31d: mov r11, rbx
    r11 = v5282;

    // 0x180e8c320: xor r11, rdi
    r11 = t185;

    // 0x180e8c323: imul r11, rdi
    r11 = t186;

    // 0x180e8c327: mov rcx, r11
    rcx = v5624;

    // 0x180e8c32a: shr rcx, 0x3c
    rcx = t187;

    // 0x180e8c32e: mov r8, r11
    r8 = v5624;

    // 0x180e8c331: shr r8, 0x20
    r8 = t188;

    // 0x180e8c335: shr r8, cl
    r8 = t189;

    // 0x180e8c342: mov r12, rbx
    r12 = v5282;

    // 0x180e8c345: xor rbx, rdx
    rbx = t190;

    // 0x180e8c348: imul rbx, rdx
    rbx = t191;

    // 0x180e8c34c: mov rcx, rbx
    rcx = v5664;

    // 0x180e8c34f: shr rcx, 0x3c
    rcx = t192;

    // 0x180e8c353: mov r9, rbx
    r9 = v5664;

    // 0x180e8c356: shr r9, 0x20
    r9 = t193;

    // 0x180e8c35a: shr r9, cl
    r9 = t194;

    // 0x180e8c35d: xor r8, r11
    r8 = t195;

    // 0x180e8c360: imul r8, rdi
    r8 = t196;

    // 0x180e8c364: xor r9, rbx
    r9 = t197;

    // 0x180e8c367: imul r9, rdx
    r9 = t198;

    // 0x180e8c36b: xor r8, r9
    r8 = t199;

    // 0x180e8c378: xor rdi, r8
    rdi = t200;

    // 0x180e8c385: mov r8, r12
    r8 = v5655;

    // 0x180e8c388: xor r8, rdx
    r8 = t201;

    // 0x180e8c38b: imul r8, rdx
    r8 = t202;

    // 0x180e8c38f: mov rcx, r8
    rcx = v5742;

    // 0x180e8c392: shr rcx, 0x3c
    rcx = t203;

    // 0x180e8c396: mov r11, r8
    r11 = v5742;

    // 0x180e8c399: shr r11, 0x20
    r11 = t204;

    // 0x180e8c39d: shr r11, cl
    r11 = t205;

    // 0x180e8c3a0: xor r11, r8
    r11 = t206;

    // 0x180e8c3a3: imul r11, rdx
    r11 = t207;

    // 0x180e8c3a7: xor r11, r9
    r11 = t208;

    // 0x180e8c3b4: xor r8, r11
    r8 = t209;

    // 0x180e8c3c1: mov r11, r12
    r11 = v5655;

    // 0x180e8c3c4: xor r11, rdx
    r11 = t210;

    // 0x180e8c3c7: imul r11, rdx
    r11 = t211;

    // 0x180e8c3cb: mov rcx, r11
    rcx = v5809;

    // 0x180e8c3ce: shr rcx, 0x3c
    rcx = t212;

    // 0x180e8c3d2: mov rbx, r11
    rbx = v5809;

    // 0x180e8c3d5: shr rbx, 0x20
    rbx = t213;

    // 0x180e8c3d9: shr rbx, cl
    rbx = t214;

    // 0x180e8c3dc: or r8, rdi
    r8 = t215;

    // 0x180e8c3df: xor rbx, r11
    rbx = t216;

    // 0x180e8c3e2: imul rbx, rdx
    rbx = t217;

    // 0x180e8c3e6: xor rbx, r9
    rbx = t218;

    // 0x180e8c3f3: xor rcx, rbx
    rcx = t219;

    // 0x180e8c3f6: imul rax, r15
    rax = t220;

    // 0x180e8c3fd: mov rdx, r14
    rdx = v5209;

    // 0x180e8c411: sub rdi, rax
    rdi = t221;

    // 0x180e8c414: imul rdi, r10
    rdi = v5900;

    // 0x180e8c418: or rcx, r8
    rcx = t222;

    // 0x180e8c420: sete cl
    rcx = t223;

    // 0x180e8c423: and ecx, edx
    rcx = t224;

    // 0x180e8c425: mov r10, rcx
    r10 = v5924;

    // 0x180e8c439: mov r8, r12
    r8 = v5655;

    // 0x180e8c43c: xor r8, rdx
    r8 = t225;

    // 0x180e8c43f: imul r8, rdx
    r8 = t226;

    // 0x180e8c443: mov rcx, r8
    rcx = v5955;

    // 0x180e8c446: shr rcx, 0x3c
    rcx = t227;

    // 0x180e8c44a: mov r11, r8
    r11 = v5955;

    // 0x180e8c44d: shr r11, 0x20
    r11 = t228;

    // 0x180e8c451: shr r11, cl
    r11 = t229;

    // 0x180e8c454: xor r11, r8
    r11 = t230;

    // 0x180e8c457: imul r11, rdx
    r11 = t231;

    // 0x180e8c45b: xor r11, r9
    r11 = t232;

    // 0x180e8c45e: add rdi, rax
    rdi = t233;

    // 0x180e8c461: sub r11, rdi
    r11 = t234;

    // 0x180e8c46e: add rax, r11
    rax = t235;

    // 0x180e8c471: imul rax, r10
    rax = t236;

    // 0x180e8c475: add rax, rdi
    rax = t237;

    // 0x180e8c482: mov r8, qword ptr [rbp - 0x48]
    r8 = v4779;

    // 0x180e8c486: xor r8, rdx
    r8 = t238;

    // 0x180e8c489: imul r8, rdx
    r8 = t239;

    // 0x180e8c48d: mov rcx, r8
    rcx = v6051;

    // 0x180e8c490: shr rcx, 0x3c
    rcx = t240;

    // 0x180e8c494: mov rdi, r8
    rdi = v6051;

    // 0x180e8c497: shr rdi, 0x20
    rdi = t241;

    // 0x180e8c49b: shr rdi, cl
    rdi = t242;

    // 0x180e8c49e: xor rdi, r8
    rdi = t243;

    // 0x180e8c4a1: imul rdi, rdx
    rdi = t244;

    // 0x180e8c4a5: xor rdi, rsi
    rdi = t245;

    // 0x180e8c4a8: mov r10, qword ptr [rbp - 0x18]
    r10 = v4275;

    // 0x180e8c4bc: sub rdx, rax
    rdx = t246;

    // 0x180e8c4cb: sub rdi, rax
    rdi = t247;

    // 0x180e8c4ce: sub rdi, rdx
    rdi = v6136;

    // 0x180e8c4db: mov r11, r12
    r11 = v5655;

    // 0x180e8c4de: xor r11, rsi
    r11 = t248;

    // 0x180e8c4e1: imul r11, rsi
    r11 = t249;

    // 0x180e8c4e5: mov rcx, r11
    rcx = v6163;

    // 0x180e8c4e8: shr rcx, 0x3c
    rcx = t250;

    // 0x180e8c4ec: mov r8, r11
    r8 = v6163;

    // 0x180e8c4ef: shr r8, 0x20
    r8 = t251;

    // 0x180e8c4f3: shr r8, cl
    r8 = t252;

    // 0x180e8c500: add r9, rdi
    r9 = t253;

    // 0x180e8c503: xor r8, r11
    r8 = t254;

    // 0x180e8c506: imul r8, rsi
    r8 = t255;

    // 0x180e8c514: mov r11, r12
    r11 = v5655;

    // 0x180e8c517: xor r11, rdi
    r11 = t256;

    // 0x180e8c51a: imul r11, rdi
    r11 = t257;

    // 0x180e8c51e: mov rcx, r11
    rcx = v6224;

    // 0x180e8c521: shr rcx, 0x3c
    rcx = t258;

    // 0x180e8c525: mov rsi, r11
    rsi = v6224;

    // 0x180e8c528: shr rsi, 0x20
    rsi = t259;

    // 0x180e8c52c: shr rsi, cl
    rsi = t260;

    // 0x180e8c52f: xor rsi, r11
    rsi = t261;

    // 0x180e8c532: imul rsi, rdi
    rsi = t262;

    // 0x180e8c536: xor r8, rsi
    r8 = t263;

    // 0x180e8c543: xor rdi, r8
    rdi = t264;

    // 0x180e8c550: mov rbx, r12
    rbx = v5655;

    // 0x180e8c553: xor rbx, r11
    rbx = t265;

    // 0x180e8c556: imul rbx, r11
    rbx = t266;

    // 0x180e8c55a: mov rcx, rbx
    rcx = v6291;

    // 0x180e8c55d: shr rcx, 0x3c
    rcx = t267;

    // 0x180e8c561: mov r8, rbx
    r8 = v6291;

    // 0x180e8c564: shr r8, 0x20
    r8 = t268;

    // 0x180e8c568: shr r8, cl
    r8 = t269;

    // 0x180e8c56b: xor r8, rbx
    r8 = t270;

    // 0x180e8c56e: imul r8, r11
    r8 = t271;

    // 0x180e8c572: xor r8, rsi
    r8 = t272;

    // 0x180e8c57f: mov rbx, r12
    rbx = v5655;

    // 0x180e8c582: xor rbx, r11
    rbx = t273;

    // 0x180e8c585: imul rbx, r11
    rbx = t274;

    // 0x180e8c589: mov rcx, rbx
    rcx = v6349;

    // 0x180e8c58c: shr rcx, 0x3c
    rcx = t275;

    // 0x180e8c590: mov r14, rbx
    r14 = v6349;

    // 0x180e8c593: shr r14, 0x20
    r14 = t276;

    // 0x180e8c597: shr r14, cl
    r14 = t277;

    // 0x180e8c5a4: xor rcx, r8
    rcx = t278;

    // 0x180e8c5a7: or rcx, rdi
    rcx = t279;

    // 0x180e8c5aa: xor r14, rbx
    r14 = t280;

    // 0x180e8c5ad: imul r14, r11
    r14 = t281;

    // 0x180e8c5b1: xor r14, rsi
    r14 = t282;

    // 0x180e8c5be: xor rsi, r14
    rsi = t283;

    // 0x180e8c5c1: or rsi, rcx
    rsi = t284;

    // 0x180e8c5c9: sete cl
    rcx = t285;

    // 0x180e8c5cc: or ecx, dword ptr [rbp - 0x50]
    rcx = t286;

    // 0x180e8c5d2: mov rsi, rcx
    rsi = v6440;

    // 0x180e8c5d9: add rax, qword ptr [rbp - 0xa8]
    rax = t287;

    // 0x180e8c5e0: add rax, rdx
    rax = v6460;

    // 0x180e8c5ed: add rcx, rax
    rcx = t288;

    // 0x180e8c5f4: add rcx, r9
    rcx = v6478;

    // 0x180e8c62f: xor rdx, qword ptr [rbp - 0x40]
    rdx = t289;

    // 0x180e8c637: mov r9, qword ptr [rbp - 0x58]
    r9 = v3154;

    // 0x180e8c63b: sub r9, rax
    r9 = t290;

    // 0x180e8c63e: mov rcx, r9
    rcx = v6563;

    // 0x180e8c641: imul rcx, qword ptr [rbp - 0x10]
    rcx = t291;

    // 0x180e8c646: add rax, rcx
    rax = t292;

    // 0x180e8c649: sub rdx, rax
    rdx = t293;

    // 0x180e8c64c: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6585;

    // 0x180e8c651: add rax, rdx
    rax = t294;

    // 0x180e8c654: add rdx, rcx
    rdx = t295;

    // 0x180e8c657: sub r9, rdx
    r9 = t296;

    // 0x180e8c65a: imul r9, qword ptr [rbp - 0x98]
    r9 = t297;

    // 0x180e8c662: add r9, rax
    r9 = t298;

    // 0x180e8c665: mov rax, qword ptr [rbp - 0x30]
    rax = v3193;

    // 0x180e8c669: sub rax, r9
    rax = t299;

    // 0x180e8c679: mov r14, qword ptr [rbp - 8]
    r14 = v5157;

    // 0x180e8c67d: mov eax, r14d
    rax = t300;

    // 0x180e8c680: and eax, edx
    rax = t301;

    // 0x180e8c682: add eax, eax
    rax = t302;

    // 0x180e8c684: lea esi, [r14 + rdx]
    rsi = t303;

    // 0x180e8c68d: and esi, ecx
    rsi = t304;

    // 0x180e8c68f: neg eax
    rax = t305;

    // 0x180e8c691: lea r10d, [r14 + rax]
    r10 = t306;

    // 0x180e8c695: add r10d, 0x3c770
    r10 = t307;

    // 0x180e8c69c: and r10d, ecx
    r10 = t308;

    // 0x180e8c69f: mov rax, r14
    rax = v6660;

    // 0x180e8c6a2: shr rax, 0x15
    rax = t309;

    // 0x180e8c6a6: mov rcx, r14
    rcx = v6660;

    // 0x180e8c6a9: shr rcx, 0x14
    rcx = t310;

    // 0x180e8c6ad: and ecx, 0xd2a14
    rcx = t311;

    // 0x180e8c6b8: setb r8b
    r8 = t312;

    // 0x180e8c6c1: seta bl
    rbx = t313;

    // 0x180e8c6c4: add eax, r8d
    rax = t314;

    // 0x180e8c6d0: lea esi, [rax + rdx]
    rsi = t315;

    // 0x180e8c6d3: mov r13d, esi
    r13 = t315;

    // 0x180e8c6d6: sub esi, ecx
    rsi = t316;

    // 0x180e8c6d8: sub esi, ebx
    rsi = t317;

    // 0x180e8c6da: mov r12d, esi
    r12 = t317;

    // 0x180e8c6dd: shl rsi, 0x15
    rsi = t318;

    // 0x180e8c6e1: or r10, rsi
    r10 = t319;

    // 0x180e8c6e9: and r13d, esi
    r13 = t320;

    // 0x180e8c6ec: and r12d, esi
    r12 = t321;

    // 0x180e8c6ef: mov r15, r14
    r15 = v6660;

    // 0x180e8c6f2: shr r15, 0x2a
    r15 = t322;

    // 0x180e8c6f6: shr r14, 0x29
    r14 = t323;

    // 0x180e8c6fa: and r14d, 0x3dc5b
    r14 = t324;

    // 0x180e8c707: setb r11b
    r11 = t325;

    // 0x180e8c712: sete sil
    rsi = t326;

    // 0x180e8c716: mov edx, esi
    rdx = t327;

    // 0x180e8c718: and edx, r8d
    rdx = t328;

    // 0x180e8c71b: or edx, r11d
    rdx = t329;

    // 0x180e8c71e: mov eax, ebx
    rax = t330;

    // 0x180e8c723: or ecx, ebx
    rcx = t331;

    // 0x180e8c725: neg ecx
    rcx = t332;

    // 0x180e8c730: sete r8b
    r8 = t333;

    // 0x180e8c734: mov ebx, r8d
    rbx = t334;

    // 0x180e8c737: and ebx, eax
    rbx = t335;

    // 0x180e8c73e: seta dil
    rdi = t336;

    // 0x180e8c742: add edx, r15d
    rdx = t337;

    // 0x180e8c74f: and r10, rax
    r10 = t338;

    // 0x180e8c752: or ebx, edi
    rbx = t339;

    // 0x180e8c75a: lea r13d, [rdx + r12]
    r13 = t340;

    // 0x180e8c75e: mov r15d, r13d
    r15 = t340;

    // 0x180e8c766: and r15d, eax
    r15 = t341;

    // 0x180e8c769: sub r13d, r14d
    r13 = t342;

    // 0x180e8c76c: sub r13d, ebx
    r13 = t343;

    // 0x180e8c76f: and eax, r13d
    rax = t344;

    // 0x180e8c775: shl r13, 0x2a
    r13 = t345;

    // 0x180e8c779: or r10, r13
    r10 = t346;

    // 0x180e8c77c: mov rax, qword ptr [rbp - 8]
    rax = v5157;

    // 0x180e8c780: mov rcx, rax
    rcx = v7096;

    // 0x180e8c783: shr rcx, 0x3e
    rcx = t347;

    // 0x180e8c787: shr rax, 0x3f
    rax = t348;

    // 0x180e8c78b: xor eax, ecx
    rax = t349;

    // 0x180e8c790: setb r12b
    r12 = t350;

    // 0x180e8c794: and sil, byte ptr [rbp - 0x58]
    rsi = t351;

    // 0x180e8c798: or r11b, sil
    r11 = t352;

    // 0x180e8c7a1: sete sil
    rsi = t353;

    // 0x180e8c7a5: and sil, r11b
    rsi = t354;

    // 0x180e8c7a8: or sil, r12b
    rsi = t355;

    // 0x180e8c7ab: xor sil, al
    rsi = t356;

    // 0x180e8c7b2: seta dl
    rdx = t357;

    // 0x180e8c7b5: and r8b, byte ptr [rbp - 0x40]
    r8 = t358;

    // 0x180e8c7b9: or dil, r8b
    rdi = t359;

    // 0x180e8c7bc: add ebx, r14d
    rbx = t360;

    // 0x180e8c7bf: sete al
    rax = t361;

    // 0x180e8c7c2: and al, dil
    rax = t362;

    // 0x180e8c7c5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6643;

    // 0x180e8c7c9: lea rcx, [r9 + rdi]
    rcx = v6625;

    // 0x180e8c7cd: neg r9
    r9 = t363;

    // 0x180e8c7d0: sub r9, rdi
    r9 = v7222;

    // 0x180e8c7d3: btr r10, 0x3f
    r10 = t364;

    // 0x180e8c7d8: add r9, r10
    r9 = t365;

    // 0x180e8c7db: or al, dl
    rax = t366;

    // 0x180e8c7dd: xor al, sil
    rax = t367;

    // 0x180e8c7e0: movzx eax, al
    rax = t368;

    // 0x180e8c7e3: shl rax, 0x3f
    rax = t369;

    // 0x180e8c7e7: add r9, rax
    r9 = t370;

    // 0x180e8c7ea: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6440;

    // 0x180e8c7f2: add r9, rcx
    r9 = v7220;

    // 0x180e8c7f5: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2820;

    // 0x180e8c7fc: mov rax, qword ptr [rbp - 0x20]
    rax = v6490;

    // 0x180e8c812: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3167;

    // 0x180e8c819: imul rax, r8
    rax = t371;

    // 0x180e8c81d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3341;

    // 0x180e8c824: add rax, r10
    rax = t372;

    // 0x180e8c827: mov r15, qword ptr [rbp - 0x10]
    r15 = v5593;

    // 0x180e8c82b: imul rax, r15
    rax = t373;

    // 0x180e8c82f: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3321;

    // 0x180e8c836: add r9, rax
    r9 = t374;

    // 0x180e8c839: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3075;

    // 0x180e8c851: add rsi, rcx
    rsi = t375;

    // 0x180e8c858: sub rcx, r9
    rcx = t376;

    // 0x180e8c865: add rsi, rcx
    rsi = t377;

    // 0x180e8c872: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2794;

    // 0x180e8c886: mov rcx, r8
    rcx = v7324;

    // 0x180e8c889: add rcx, r10
    rcx = t378;

    // 0x180e8c894: sub rcx, rax
    rcx = t379;

    // 0x180e8c897: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3360;

    // 0x180e8c89e: sub r8, rax
    r8 = t380;

    // 0x180e8c8a1: sub rdi, rax
    rdi = t381;

    // 0x180e8c8a4: mov r10, qword ptr [rbp - 0x38]
    r10 = v5880;

    // 0x180e8c8a8: imul rsi, r10
    rsi = v7406;

    // 0x180e8c8ac: sub rcx, rsi
    rcx = t382;

    // 0x180e8c8af: sub r8, rsi
    r8 = t383;

    // 0x180e8c8b2: sub rdi, rsi
    rdi = t384;

    // 0x180e8c8b5: add rsi, r9
    rsi = t385;

    // 0x180e8c8b8: mov r11, qword ptr [rbp - 0x98]
    r11 = v5924;

    // 0x180e8c8bf: imul rcx, r11
    rcx = t386;

    // 0x180e8c8c3: sub r8, rcx
    r8 = t387;

    // 0x180e8c8c6: sub rdi, rcx
    rdi = t388;

    // 0x180e8c8c9: add rsi, rcx
    rsi = t389;

    // 0x180e8c8cc: mov r14, qword ptr [rbp - 0x48]
    r14 = v6119;

    // 0x180e8c8d4: sub rdi, r8
    rdi = v7535;

    // 0x180e8c8d7: add rsi, r8
    rsi = v7543;

    // 0x180e8c8e4: add rax, rsi
    rax = t390;

    // 0x180e8c8eb: add rax, rdi
    rax = v7575;

    // 0x180e8c8ee: mov rdi, r13
    rdi = v7296;

    // 0x180e8c902: mov rax, rbx
    rax = v7416;

    // 0x180e8c912: mov rax, qword ptr [rbp - 0x78]
    rax = v2991;

    // 0x180e8c916: or rax, rsi
    rax = v7625;

    // 0x180e8c919: or rax, r14
    rax = v7551;

    // 0x180e8c92a: imul r9, r15
    r9 = t391;

    // 0x180e8c938: add rax, r9
    rax = t392;

    // 0x180e8c93b: mov rcx, r10
    rcx = v7483;

    // 0x180e8c93e: imul rax, r10
    rax = v7667;

    // 0x180e8c946: sub r9, rax
    r9 = t393;

    // 0x180e8c953: add r15, r9
    r15 = t394;

    // 0x180e8c956: imul r15, r11
    r15 = t395;

    // 0x180e8c95a: sub r9, r15
    r9 = t396;

    // 0x180e8c967: add rbx, r9
    rbx = t397;

    // 0x180e8c96e: mov r10, r14
    r10 = v7551;

    // 0x180e8c971: or r10, rcx
    r10 = v7675;

    // 0x180e8c974: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4245;

    // 0x180e8c97b: or r8, rsi
    r8 = v7745;

    // 0x180e8c97e: sub r9, rbx
    r9 = v7714;

    // 0x180e8c98b: add r13, r9
    r13 = t398;

    // 0x180e8c98e: or r8, rdx
    r8 = v7747;

    // 0x180e8c995: mov r14, rdx
    r14 = v7282;

    // 0x180e8c998: or r14, r11
    r14 = v7521;

    // 0x180e8c99b: or r10, r14
    r10 = t399;

    // 0x180e8c9a8: imul r9, r10
    r9 = t400;

    // 0x180e8c9b6: add r11, r9
    r11 = t401;

    // 0x180e8c9c8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3219;

    // 0x180e8c9cc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2792;

    // 0x180e8c9d0: sub rdx, rsi
    rdx = t402;

    // 0x180e8c9d3: mov r11, qword ptr [rbp - 0x70]
    r11 = v3124;

    // 0x180e8c9d7: mov rax, qword ptr [rbp - 8]
    rax = v5157;

    // 0x180e8c9db: sub r11, rax
    r11 = t403;

    // 0x180e8c9de: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5593;

    // 0x180e8c9e2: imul r11, rcx
    r11 = t404;

    // 0x180e8c9ea: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3109;

    // 0x180e8c9f1: sub r9, rax
    r9 = t403;

    // 0x180e8c9f4: sub r9, r11
    r9 = t405;

    // 0x180e8c9f7: imul r9, r10
    r9 = t406;

    // 0x180e8c9fb: mov r11, r9
    r11 = v7889;

    // 0x180e8ca08: imul r9, r10
    r9 = t407;

    // 0x180e8ca0c: or r10, rcx
    r10 = t408;

    // 0x180e8ca0f: imul r10, rdx
    r10 = t409;

    // 0x180e8ca13: add r10, rsi
    r10 = t410;

    // 0x180e8ca2a: imul r8, r10
    r8 = v7933;

    // 0x180e8ca53: add rax, qword ptr [rbp - 0xa0]
    rax = t411;

    // 0x180e8ca5a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7641;

    // 0x180e8ca5e: or rcx, r14
    rcx = v7785;

    // 0x180e8ca61: imul rcx, rax
    rcx = t412;

    // 0x180e8ca65: mov rax, qword ptr [rbp - 0x30]
    rax = v7377;

    // 0x180e8ca69: add rax, rcx
    rax = t413;

    // 0x180e8ca73: mov rax, qword ptr [rbp - 8]
    rax = v5157;

    // 0x180e8ca77: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7856;

    // 0x180e8ca7b: add rax, rcx
    rax = t414;

    // 0x180e8ca7e: add r11, rax
    r11 = t415;

    // 0x180e8ca92: add rax, r9
    rax = t416;

    // 0x180e8cab5: add rax, qword ptr [rbp - 0xb0]
    rax = t417;

    // 0x180e8cacd: imul rax, qword ptr [rbp - 0x10]
    rax = t418;

    // 0x180e8cad2: add rax, qword ptr [rbp - 0x88]
    rax = t419;

    // 0x180e8cad9: add rax, qword ptr [rbp - 0x28]
    rax = t420;

    // 0x180e8cadd: add rax, r15
    rax = t421;

    // 0x180e8cae0: add rax, rbx
    rax = v8133;

    // 0x180e8cae3: add rax, r13
    rax = v8141;

    // 0x180e8cae6: add rax, qword ptr [rbp - 0x20]
    rax = t422;

    // 0x180e8caf4: add rcx, rax
    rcx = t423;

    // 0x180e8caf7: mov r12, rdi
    r12 = v7595;

    // 0x180e8cb01: pop rbp
    rbp = v2057;

    // 0x1804041de: mov rsp, r12
    rsp = v8175;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7288;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7587;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7815;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7912;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7963;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8007;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8038;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8067;

    // 0x1801987f6: mov rdi, rcx
    rdi = v8217;

    // 0x180198803: mov r8, rcx
    r8 = v8217;

    // 0x180198806: imul r8, rax
    r8 = t424;

    // 0x18019880a: mov r14, r8
    r14 = v8355;

    // 0x18019880d: shr r14, 0x20
    r14 = t425;

    // 0x180198811: mov rcx, r8
    rcx = v8355;

    // 0x180198814: shr rcx, 0x3c
    rcx = t426;

    // 0x180198818: shr r14, cl
    r14 = t427;

    // 0x18019881b: mov rsi, rdx
    rsi = v8219;

    // 0x18019881e: xor r14, r8
    r14 = t428;

    // 0x180198821: imul r14, rax
    r14 = t429;

    // 0x180198825: xor r14, rdi
    r14 = t430;

    // 0x180198832: imul rax, r14
    rax = t431;

    // 0x18019883d: neg rax
    rax = t432;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t433;

    // 0x180198859: neg rax
    rax = t434;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t435;

    // 0x180198875: neg rax
    rax = t436;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t437;

    // 0x180198894: xor r8, rdi
    r8 = t438;

    // 0x180198897: xor r8, rax
    r8 = t439;

    // 0x1801988a4: imul rax, r14
    rax = t440;

    // 0x1801988af: sub r9, rax
    r9 = t441;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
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
    *(uint8_t*)0x7fff001fee7f = t449;
    *(uint8_t*)0x7fff001fee7e = t450;
    *(uint8_t*)0x7fff001fee7d = t451;
    *(uint8_t*)0x7fff001fee7c = t452;
    *(uint8_t*)0x7fff001fee7b = t453;
    *(uint8_t*)0x7fff001fee7a = t454;
    *(uint8_t*)0x7fff001fee79 = t455;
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
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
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
    *(uint8_t*)0x7fff001feebf = t463;
    *(uint8_t*)0x7fff001feebe = t464;
    *(uint8_t*)0x7fff001feebd = t465;
    *(uint8_t*)0x7fff001feebc = t466;
    *(uint8_t*)0x7fff001feebb = t467;
    *(uint8_t*)0x7fff001feeba = t468;
    *(uint8_t*)0x7fff001feeb9 = t469;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t470;
    *(uint8_t*)0x7fff001feec6 = t471;
    *(uint8_t*)0x7fff001feec5 = t472;
    *(uint8_t*)0x7fff001feec4 = t473;
    *(uint8_t*)0x7fff001feec3 = t474;
    *(uint8_t*)0x7fff001feec2 = t475;
    *(uint8_t*)0x7fff001feec1 = t476;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t477;
    *(uint8_t*)0x7fff001feee6 = t478;
    *(uint8_t*)0x7fff001feee5 = t479;
    *(uint8_t*)0x7fff001feee4 = t480;
    *(uint8_t*)0x7fff001feee3 = t481;
    *(uint8_t*)0x7fff001feee2 = t482;
    *(uint8_t*)0x7fff001feee1 = t483;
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
    *(uint8_t*)0x7fff001feeff = t484;
    *(uint8_t*)0x7fff001feefe = t485;
    *(uint8_t*)0x7fff001feefd = t486;
    *(uint8_t*)0x7fff001feefc = t487;
    *(uint8_t*)0x7fff001feefb = t488;
    *(uint8_t*)0x7fff001feefa = t489;
    *(uint8_t*)0x7fff001feef9 = t490;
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
    *(uint8_t*)0x7fff001fef0f = t491;
    *(uint8_t*)0x7fff001fef0e = t492;
    *(uint8_t*)0x7fff001fef0d = t493;
    *(uint8_t*)0x7fff001fef0c = t494;
    *(uint8_t*)0x7fff001fef0b = t495;
    *(uint8_t*)0x7fff001fef0a = t496;
    *(uint8_t*)0x7fff001fef09 = t497;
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
    *(uint8_t*)0x7fff001fef37 = t498;
    *(uint8_t*)0x7fff001fef36 = t499;
    *(uint8_t*)0x7fff001fef35 = t500;
    *(uint8_t*)0x7fff001fef34 = t501;
    *(uint8_t*)0x7fff001fef33 = t502;
    *(uint8_t*)0x7fff001fef32 = t503;
    *(uint8_t*)0x7fff001fef31 = t504;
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
    *(uint8_t*)0x7fff001fef67 = t505;
    *(uint8_t*)0x7fff001fef66 = t506;
    *(uint8_t*)0x7fff001fef65 = t507;
    *(uint8_t*)0x7fff001fef64 = t508;
    *(uint8_t*)0x7fff001fef63 = t509;
    *(uint8_t*)0x7fff001fef62 = t510;
    *(uint8_t*)0x7fff001fef61 = t511;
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
    *(uint8_t*)0x7fff001fef7f = t512;
    *(uint8_t*)0x7fff001fef7e = t513;
    *(uint8_t*)0x7fff001fef7d = t514;
    *(uint8_t*)0x7fff001fef7c = t515;
    *(uint8_t*)0x7fff001fef7b = t516;
    *(uint8_t*)0x7fff001fef7a = t517;
    *(uint8_t*)0x7fff001fef79 = t518;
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
    *(uint8_t*)0x7fff001fefbf = t519;
    *(uint8_t*)0x7fff001fefbe = t520;
    *(uint8_t*)0x7fff001fefbd = t521;
    *(uint8_t*)0x7fff001fefbc = t522;
    *(uint8_t*)0x7fff001fefbb = t523;
    *(uint8_t*)0x7fff001fefba = t524;
    *(uint8_t*)0x7fff001fefb9 = t525;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f5066: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815cd557: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815cd568: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e8bad5: push rbp
    *(uint8_t*)0x7fff001fee37 = t519;
    *(uint8_t*)0x7fff001fee36 = t520;
    *(uint8_t*)0x7fff001fee35 = t521;
    *(uint8_t*)0x7fff001fee34 = t522;
    *(uint8_t*)0x7fff001fee33 = t523;
    *(uint8_t*)0x7fff001fee32 = t524;
    *(uint8_t*)0x7fff001fee31 = t525;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e8baf2: mov eax, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x180e8baf4: and eax, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x180e8baf6: lea r9d, [rcx + 0x1c]
    *(bytes<0>*)<sym> = t528;

    // 0x180e8bafa: and r9d, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x180e8bb06: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t530;
    *(uint8_t*)0x7fff001fedd6 = t531;
    *(uint8_t*)0x7fff001fedd5 = t532;
    *(uint8_t*)0x7fff001fedd4 = t533;
    *(uint8_t*)0x7fff001fedd3 = t534;
    *(uint8_t*)0x7fff001fedd2 = t535;
    *(uint8_t*)0x7fff001fedd1 = t536;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x180e8bb0e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t537;
    *(uint8_t*)0x7fff001fedfe = t538;
    *(uint8_t*)0x7fff001fedfd = t539;
    *(uint8_t*)0x7fff001fedfc = t540;
    *(uint8_t*)0x7fff001fedfb = t541;
    *(uint8_t*)0x7fff001fedfa = t542;
    *(uint8_t*)0x7fff001fedf9 = t543;
    *(uint64_t*)0x7fff001fedf8 = v2837;

    // 0x180e8bb12: mov ecx, edx
    *(bytes<0>*)<sym> = t544;

    // 0x180e8bb14: and ecx, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x180e8bb16: cmp r9d, eax
    *(bytes<0>*)<sym> = t546;

    // 0x180e8bb19: mov eax, edx
    *(bytes<0>*)<sym> = t544;

    // 0x180e8bb1b: adc eax, 0
    *(bytes<0>*)<sym> = t547;

    // 0x180e8bb20: and edx, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x180e8bb2d: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t549;
    *(uint8_t*)0x7fff001fee2e = t550;
    *(uint8_t*)0x7fff001fee2d = t551;
    *(uint8_t*)0x7fff001fee2c = t552;
    *(uint8_t*)0x7fff001fee2b = t553;
    *(uint8_t*)0x7fff001fee2a = t554;
    *(uint8_t*)0x7fff001fee29 = t555;
    *(uint64_t*)0x7fff001fee28 = v2910;

    // 0x180e8bb31: cmp edx, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x180e8bb33: mov eax, edi
    *(bytes<0>*)<sym> = t557;

    // 0x180e8bb39: movzx eax, ax
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x180e8bb5c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1cc0db43a5482183;

    // 0x180e8bb62: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2991;

    // 0x180e8bb72: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1cc0db43a5482184;

    // 0x180e8bb78: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3021;

    // 0x180e8bb93: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x180e8bb97: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2820;

    // 0x180e8bba5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t560;
    *(uint8_t*)0x7fff001fed4e = t561;
    *(uint8_t*)0x7fff001fed4d = t562;
    *(uint8_t*)0x7fff001fed4c = t563;
    *(uint8_t*)0x7fff001fed4b = t564;
    *(uint8_t*)0x7fff001fed4a = t565;
    *(uint8_t*)0x7fff001fed49 = t566;
    *(uint64_t*)0x7fff001fed48 = v3075;

    // 0x180e8bbb0: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t567;
    *(uint8_t*)0x7fff001fee1e = t568;
    *(uint8_t*)0x7fff001fee1d = t569;
    *(uint8_t*)0x7fff001fee1c = t570;
    *(uint8_t*)0x7fff001fee1b = t571;
    *(uint8_t*)0x7fff001fee1a = t572;
    *(uint8_t*)0x7fff001fee19 = t573;
    *(uint64_t*)0x7fff001fee18 = v3094;

    // 0x180e8bbbb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3109;

    // 0x180e8bbd3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x9c;
    *(uint8_t*)0x7fff001fed8e = 0xbb;
    *(uint8_t*)0x7fff001fed8d = 0x9c;
    *(uint8_t*)0x7fff001fed8c = 0xbc;
    *(uint8_t*)0x7fff001fed8b = 0x5a;
    *(uint8_t*)0x7fff001fed8a = 0xa4;
    *(uint8_t*)0x7fff001fed89 = 0x70;
    *(uint64_t*)0x7fff001fed88 = v3128;

    // 0x180e8bbde: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v3141;

    // 0x180e8bbe9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t574;
    *(uint8_t*)0x7fff001fedde = t575;
    *(uint8_t*)0x7fff001feddd = t576;
    *(uint8_t*)0x7fff001feddc = t577;
    *(uint8_t*)0x7fff001feddb = t578;
    *(uint8_t*)0x7fff001fedda = t579;
    *(uint8_t*)0x7fff001fedd9 = t580;
    *(uint64_t*)0x7fff001fedd8 = v3154;

    // 0x180e8bbf4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t581;
    *(uint8_t*)0x7fff001fed5e = t582;
    *(uint8_t*)0x7fff001fed5d = t583;
    *(uint8_t*)0x7fff001fed5c = t584;
    *(uint8_t*)0x7fff001fed5b = t585;
    *(uint8_t*)0x7fff001fed5a = t586;
    *(uint8_t*)0x7fff001fed59 = t587;
    *(uint64_t*)0x7fff001fed58 = v3167;

    // 0x180e8bc02: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3180;

    // 0x180e8bc10: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t588;
    *(uint8_t*)0x7fff001fee06 = t589;
    *(uint8_t*)0x7fff001fee05 = t590;
    *(uint8_t*)0x7fff001fee04 = t591;
    *(uint8_t*)0x7fff001fee03 = t592;
    *(uint8_t*)0x7fff001fee02 = t593;
    *(uint8_t*)0x7fff001fee01 = t594;
    *(uint64_t*)0x7fff001fee00 = v3193;

    // 0x180e8bc1b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3206;

    // 0x180e8bc26: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t595;
    *(uint8_t*)0x7fff001fedce = t596;
    *(uint8_t*)0x7fff001fedcd = t597;
    *(uint8_t*)0x7fff001fedcc = t598;
    *(uint8_t*)0x7fff001fedcb = t599;
    *(uint8_t*)0x7fff001fedca = t600;
    *(uint8_t*)0x7fff001fedc9 = t601;
    *(uint64_t*)0x7fff001fedc8 = v3219;

    // 0x180e8bc31: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v3232;

    // 0x180e8bc3c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t602;
    *(uint8_t*)0x7fff001fed96 = t603;
    *(uint8_t*)0x7fff001fed95 = t604;
    *(uint8_t*)0x7fff001fed94 = t605;
    *(uint8_t*)0x7fff001fed93 = t606;
    *(uint8_t*)0x7fff001fed92 = t607;
    *(uint8_t*)0x7fff001fed91 = t608;
    *(uint64_t*)0x7fff001fed90 = v3245;

    // 0x180e8bc4a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t609;
    *(uint8_t*)0x7fff001fedf6 = t610;
    *(uint8_t*)0x7fff001fedf5 = t611;
    *(uint8_t*)0x7fff001fedf4 = t612;
    *(uint8_t*)0x7fff001fedf3 = t613;
    *(uint8_t*)0x7fff001fedf2 = t614;
    *(uint8_t*)0x7fff001fedf1 = t615;
    *(uint64_t*)0x7fff001fedf0 = v3258;

    // 0x180e8bc55: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3271;

    // 0x180e8bc89: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x30;
    *(uint8_t*)0x7fff001fed6e = 0x6c;
    *(uint8_t*)0x7fff001fed6d = 0x5f;
    *(uint8_t*)0x7fff001fed6c = 0x60;
    *(uint8_t*)0x7fff001fed6b = 0xea;
    *(uint8_t*)0x7fff001fed6a = 0xa1;
    *(uint8_t*)0x7fff001fed69 = 0xd7;
    *(uint64_t*)0x7fff001fed68 = v3321;

    // 0x180e8bc9d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x93;
    *(uint8_t*)0x7fff001fed76 = 0xc1;
    *(uint8_t*)0x7fff001fed75 = 0x1d;
    *(uint8_t*)0x7fff001fed74 = 0xc9;
    *(uint8_t*)0x7fff001fed73 = 0xb9;
    *(uint8_t*)0x7fff001fed72 = 0x7d;
    *(uint8_t*)0x7fff001fed71 = 0xca;
    *(uint64_t*)0x7fff001fed70 = v3341;

    // 0x180e8bca7: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t616;
    *(uint8_t*)0x7fff001fed56 = t617;
    *(uint8_t*)0x7fff001fed55 = t618;
    *(uint8_t*)0x7fff001fed54 = t619;
    *(uint8_t*)0x7fff001fed53 = t620;
    *(uint8_t*)0x7fff001fed52 = t621;
    *(uint8_t*)0x7fff001fed51 = t622;
    *(uint64_t*)0x7fff001fed50 = v3360;

    // 0x180e8bcc9: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3124;

    // 0x180e8bcdf: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bcea: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bd17: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bd21: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bd30: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bd3c: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bd72: lea r9d, [rax + 0x20]
    *(bytes<0>*)<sym> = t623;

    // 0x180e8bd76: and r9d, edx
    *(bytes<0>*)<sym> = t624;

    // 0x180e8bd7b: cmp r9d, 0x20
    *(bytes<0>*)<sym> = t625;

    // 0x180e8bd86: add edx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x180e8bd94: test edx, 0xffffff
    *(bytes<0>*)<sym> = t627;

    // 0x180e8bd9d: and ecx, eax
    *(bytes<0>*)<sym> = t628;

    // 0x180e8bd9f: add ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t629;

    // 0x180e8bdd3: lea r11d, [rsi + r15]
    *(bytes<0>*)<sym> = t630;

    // 0x180e8bde0: mov r10d, r15d
    *(bytes<0>*)<sym> = t630;

    // 0x180e8bde8: and r10d, eax
    *(bytes<0>*)<sym> = t631;

    // 0x180e8bdeb: and r8d, eax
    *(bytes<0>*)<sym> = t632;

    // 0x180e8bdee: and r11d, eax
    *(bytes<0>*)<sym> = t632;

    // 0x180e8bdf6: shr r15d, 0xc
    *(bytes<0>*)<sym> = t633;

    // 0x180e8be05: and r15d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x180e8be0f: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be19: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be26: and r12d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x180e8be2e: and ecx, eax
    *(bytes<0>*)<sym> = t635;

    // 0x180e8be30: shl eax, 0xc
    *(bytes<0>*)<sym> = t636;

    // 0x180e8be33: or eax, r11d
    *(bytes<0>*)<sym> = t637;

    // 0x180e8be3a: mov r11d, r8d
    *(bytes<0>*)<sym> = t638;

    // 0x180e8be3d: shr r11d, 0x18
    *(bytes<0>*)<sym> = t639;

    // 0x180e8be47: cmp r15w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be52: test r14d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be63: cmp cx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be70: test edx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be90: and eax, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x180e8be92: movzx edx, sil
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x180e8be96: shl edx, 0x18
    *(bytes<0>*)<sym> = t643;

    // 0x180e8be99: or eax, edx
    *(bytes<0>*)<sym> = t644;

    // 0x180e8be9b: mov dword ptr [r13 + r9], eax
    *(uint8_t*)0x7fff001feda3 = t645;
    *(uint8_t*)0x7fff001feda2 = t646;
    *(uint8_t*)0x7fff001feda1 = t647;
    *(uint32_t*)0x7fff001feda0 = v4211;

    // 0x180e8beb0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf7c5ada727857111;

    // 0x180e8beb6: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4245;

    // 0x180e8bec9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf7c5ada727857112;

    // 0x180e8bed2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4275;

    // 0x180e8bf2b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4360;

    // 0x180e8bf85: mov r8d, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x180e8bf88: and r8d, esi
    *(bytes<0>*)<sym> = t649;

    // 0x180e8bf8b: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t650;

    // 0x180e8bf8e: and edx, esi
    *(bytes<0>*)<sym> = t651;

    // 0x180e8bf9e: mov r10d, r14d
    *(bytes<0>*)<sym> = t652;

    // 0x180e8bfa1: and r10d, esi
    *(bytes<0>*)<sym> = t653;

    // 0x180e8bfa6: cmp r8d, edx
    *(bytes<0>*)<sym> = t654;

    // 0x180e8bfac: add r11d, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x180e8bfaf: add r14d, r11d
    *(bytes<0>*)<sym> = t656;

    // 0x180e8bfc2: and r13d, r8d
    *(bytes<0>*)<sym> = t657;

    // 0x180e8bfd3: mov r14d, r12d
    *(bytes<0>*)<sym> = t658;

    // 0x180e8bfd6: and r14d, r8d
    *(bytes<0>*)<sym> = t659;

    // 0x180e8bfdc: cmp r10d, r13d
    *(bytes<0>*)<sym> = t660;

    // 0x180e8bfe6: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t661;

    // 0x180e8bff1: mov r11d, r10d
    *(bytes<0>*)<sym> = t662;

    // 0x180e8bff4: and r11d, ebx
    *(bytes<0>*)<sym> = t663;

    // 0x180e8bff7: or r11d, r8d
    *(bytes<0>*)<sym> = t664;

    // 0x180e8bffa: add r11d, esi
    *(bytes<0>*)<sym> = t665;

    // 0x180e8bffd: add r12d, r11d
    *(bytes<0>*)<sym> = t666;

    // 0x180e8c01f: xor ecx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x180e8c026: and esi, eax
    *(bytes<0>*)<sym> = t668;

    // 0x180e8c028: cmp r14d, esi
    *(bytes<0>*)<sym> = t669;

    // 0x180e8c034: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t670;

    // 0x180e8c045: movzx eax, bl
    *(bytes<0>*)<sym> = t671;
    *(bytes<0>*)<sym> = t672;

    // 0x180e8c0c9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t673;
    *(uint8_t*)0x7fff001fedee = t674;
    *(uint8_t*)0x7fff001feded = t675;
    *(uint8_t*)0x7fff001fedec = t676;
    *(uint8_t*)0x7fff001fedeb = t677;
    *(uint8_t*)0x7fff001fedea = t678;
    *(uint8_t*)0x7fff001fede9 = t679;
    *(uint64_t*)0x7fff001fede8 = v4779;

    // 0x180e8c13a: cmp r11, rax
    *(bytes<0>*)<sym> = t680;

    // 0x180e8c145: and eax, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x180e8c147: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t682;
    *(uint8_t*)0x7fff001fede6 = t683;
    *(uint8_t*)0x7fff001fede5 = t684;
    *(uint8_t*)0x7fff001fede4 = t685;
    *(uint8_t*)0x7fff001fede3 = t686;
    *(uint8_t*)0x7fff001fede2 = t687;
    *(uint8_t*)0x7fff001fede1 = t688;
    *(uint64_t*)0x7fff001fede0 = v5069;

    // 0x180e8c186: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = v4220;
    *(uint8_t*)0x7fff001fee2a = v4221;
    *(uint8_t*)0x7fff001fee29 = v4222;
    *(uint64_t*)0x7fff001fee28 = v5157;

    // 0x180e8c1cb: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = v4220;
    *(uint8_t*)0x7fff001feda2 = v4221;
    *(uint8_t*)0x7fff001feda1 = v4222;
    *(uint64_t*)0x7fff001feda0 = v5157;

    // 0x180e8c2a9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t689;
    *(uint8_t*)0x7fff001fed86 = t690;
    *(uint8_t*)0x7fff001fed85 = t691;
    *(uint8_t*)0x7fff001fed84 = t692;
    *(uint8_t*)0x7fff001fed83 = t693;
    *(uint8_t*)0x7fff001fed82 = t694;
    *(uint8_t*)0x7fff001fed81 = t695;
    *(uint64_t*)0x7fff001fed80 = v5476;

    // 0x180e8c2ff: cmp r11, rcx
    *(bytes<0>*)<sym> = t696;

    // 0x180e8c30a: and ecx, edi
    *(bytes<0>*)<sym> = t697;

    // 0x180e8c30f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t698;
    *(uint8_t*)0x7fff001fee26 = t699;
    *(uint8_t*)0x7fff001fee25 = t700;
    *(uint8_t*)0x7fff001fee24 = t701;
    *(uint8_t*)0x7fff001fee23 = t702;
    *(uint8_t*)0x7fff001fee22 = t703;
    *(uint8_t*)0x7fff001fee21 = t704;
    *(uint64_t*)0x7fff001fee20 = v5593;

    // 0x180e8c403: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5880;

    // 0x180e8c423: and ecx, edx
    *(bytes<0>*)<sym> = t705;

    // 0x180e8c428: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t706;
    *(uint8_t*)0x7fff001fed9e = t707;
    *(uint8_t*)0x7fff001fed9d = t708;
    *(uint8_t*)0x7fff001fed9c = t709;
    *(uint8_t*)0x7fff001fed9b = t710;
    *(uint8_t*)0x7fff001fed9a = t711;
    *(uint8_t*)0x7fff001fed99 = t712;
    *(uint64_t*)0x7fff001fed98 = v5924;

    // 0x180e8c4c7: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6119;

    // 0x180e8c5cc: or ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t713;

    // 0x180e8c5d5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6440;

    // 0x180e8c5f7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t714;
    *(uint8_t*)0x7fff001fee16 = t715;
    *(uint8_t*)0x7fff001fee15 = t716;
    *(uint8_t*)0x7fff001fee14 = t717;
    *(uint8_t*)0x7fff001fee13 = t718;
    *(uint8_t*)0x7fff001fee12 = t719;
    *(uint8_t*)0x7fff001fee11 = t720;
    *(uint64_t*)0x7fff001fee10 = v6490;

    // 0x180e8c670: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6643;

    // 0x180e8c67d: mov eax, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x180e8c680: and eax, edx
    *(bytes<0>*)<sym> = t722;

    // 0x180e8c682: add eax, eax
    *(bytes<0>*)<sym> = t723;

    // 0x180e8c684: lea esi, [r14 + rdx]
    *(bytes<0>*)<sym> = t724;

    // 0x180e8c68d: and esi, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x180e8c68f: neg eax
    *(bytes<0>*)<sym> = t726;

    // 0x180e8c691: lea r10d, [r14 + rax]
    *(bytes<0>*)<sym> = t727;

    // 0x180e8c695: add r10d, 0x3c770
    *(bytes<0>*)<sym> = t728;

    // 0x180e8c69c: and r10d, ecx
    *(bytes<0>*)<sym> = t729;

    // 0x180e8c6ad: and ecx, 0xd2a14
    *(bytes<0>*)<sym> = t730;

    // 0x180e8c6b6: cmp esi, edx
    *(bytes<0>*)<sym> = t731;

    // 0x180e8c6be: cmp r10d, esi
    *(bytes<0>*)<sym> = t732;

    // 0x180e8c6c4: add eax, r8d
    *(bytes<0>*)<sym> = t733;

    // 0x180e8c6c7: mov dword ptr [rbp - 0x58], r8d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = t734;

    // 0x180e8c6d0: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t735;

    // 0x180e8c6d6: sub esi, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x180e8c6d8: sub esi, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x180e8c6e9: and r13d, esi
    *(bytes<0>*)<sym> = t738;

    // 0x180e8c6ec: and r12d, esi
    *(bytes<0>*)<sym> = t739;

    // 0x180e8c6fa: and r14d, 0x3dc5b
    *(bytes<0>*)<sym> = t740;

    // 0x180e8c704: cmp r13d, edx
    *(bytes<0>*)<sym> = t741;

    // 0x180e8c70d: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t742;

    // 0x180e8c716: mov edx, esi
    *(bytes<0>*)<sym> = t743;

    // 0x180e8c718: and edx, r8d
    *(bytes<0>*)<sym> = t744;

    // 0x180e8c71b: or edx, r11d
    *(bytes<0>*)<sym> = t745;

    // 0x180e8c71e: mov eax, ebx
    *(bytes<0>*)<sym> = t746;

    // 0x180e8c720: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t746;

    // 0x180e8c723: or ecx, ebx
    *(bytes<0>*)<sym> = t747;

    // 0x180e8c725: neg ecx
    *(bytes<0>*)<sym> = t748;

    // 0x180e8c72a: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t749;

    // 0x180e8c734: mov ebx, r8d
    *(bytes<0>*)<sym> = t750;

    // 0x180e8c737: and ebx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x180e8c73b: cmp r12d, r13d
    *(bytes<0>*)<sym> = t752;

    // 0x180e8c742: add edx, r15d
    *(bytes<0>*)<sym> = t753;

    // 0x180e8c752: or ebx, edi
    *(bytes<0>*)<sym> = t754;

    // 0x180e8c75a: lea r13d, [rdx + r12]
    *(bytes<0>*)<sym> = t755;

    // 0x180e8c766: and r15d, eax
    *(bytes<0>*)<sym> = t756;

    // 0x180e8c769: sub r13d, r14d
    *(bytes<0>*)<sym> = t757;

    // 0x180e8c76c: sub r13d, ebx
    *(bytes<0>*)<sym> = t758;

    // 0x180e8c76f: and eax, r13d
    *(bytes<0>*)<sym> = t759;

    // 0x180e8c772: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = t760;
    *(uint8_t*)0x7fff001fede2 = t761;
    *(uint8_t*)0x7fff001fede1 = t762;
    *(uint32_t*)0x7fff001fede0 = v7067;

    // 0x180e8c78b: xor eax, ecx
    *(bytes<0>*)<sym> = t763;

    // 0x180e8c78d: cmp r15d, r12d
    *(bytes<0>*)<sym> = t764;

    // 0x180e8c79b: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t765;

    // 0x180e8c7ae: cmp dword ptr [rbp - 0x50], r15d
    *(bytes<0>*)<sym> = t766;

    // 0x180e8c7bc: add ebx, r14d
    *(bytes<0>*)<sym> = t767;

    // 0x180e8c7e0: movzx eax, al
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x180e8c800: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t770;
    *(uint8_t*)0x7fff001fee46 = t771;
    *(uint8_t*)0x7fff001fee45 = t772;
    *(uint8_t*)0x7fff001fee44 = t773;
    *(uint8_t*)0x7fff001fee43 = t774;
    *(uint8_t*)0x7fff001fee42 = t775;
    *(uint8_t*)0x7fff001fee41 = t776;
    *(uint64_t*)0x7fff001fee40 = v7298;

    // 0x180e8c804: mov qword ptr [r13 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t777;
    *(uint8_t*)0x7fff001feebe = t778;
    *(uint8_t*)0x7fff001feebd = t779;
    *(uint8_t*)0x7fff001feebc = t780;
    *(uint8_t*)0x7fff001feebb = t781;
    *(uint8_t*)0x7fff001feeba = t782;
    *(uint8_t*)0x7fff001feeb9 = t783;
    *(uint64_t*)0x7fff001feeb8 = v7288;

    // 0x180e8c840: sub qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t784;
    *(uint8_t*)0x7fff001fed96 = t785;
    *(uint8_t*)0x7fff001fed95 = t786;
    *(uint8_t*)0x7fff001fed94 = t787;
    *(uint8_t*)0x7fff001fed93 = t788;
    *(uint8_t*)0x7fff001fed92 = t789;
    *(uint8_t*)0x7fff001fed91 = t790;
    *(uint64_t*)0x7fff001fed90 = t791;

    // 0x180e8c854: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t792;
    *(uint8_t*)0x7fff001fee06 = t793;
    *(uint8_t*)0x7fff001fee05 = t794;
    *(uint8_t*)0x7fff001fee04 = t795;
    *(uint8_t*)0x7fff001fee03 = t796;
    *(uint8_t*)0x7fff001fee02 = t797;
    *(uint8_t*)0x7fff001fee01 = t798;
    *(uint64_t*)0x7fff001fee00 = v7377;

    // 0x180e8c8f1: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t799;
    *(uint8_t*)0x7fff001feec6 = t800;
    *(uint8_t*)0x7fff001feec5 = t801;
    *(uint8_t*)0x7fff001feec4 = t802;
    *(uint8_t*)0x7fff001feec3 = t803;
    *(uint8_t*)0x7fff001feec2 = t804;
    *(uint8_t*)0x7fff001feec1 = t805;
    *(uint64_t*)0x7fff001feec0 = v7587;

    // 0x180e8c91c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7641;

    // 0x180e8c942: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t806;
    *(uint8_t*)0x7fff001fee0e = t807;
    *(uint8_t*)0x7fff001fee0d = t808;
    *(uint8_t*)0x7fff001fee0c = t809;
    *(uint8_t*)0x7fff001fee0b = t810;
    *(uint8_t*)0x7fff001fee0a = t811;
    *(uint8_t*)0x7fff001fee09 = t812;
    *(uint64_t*)0x7fff001fee08 = v7677;

    // 0x180e8c9c1: mov qword ptr [rdi + 0x88], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7815;

    // 0x180e8c9e6: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t813;
    *(uint8_t*)0x7fff001fedc6 = t814;
    *(uint8_t*)0x7fff001fedc5 = t815;
    *(uint8_t*)0x7fff001fedc4 = t816;
    *(uint8_t*)0x7fff001fedc3 = t817;
    *(uint8_t*)0x7fff001fedc2 = t818;
    *(uint8_t*)0x7fff001fedc1 = t819;
    *(uint64_t*)0x7fff001fedc0 = v7856;

    // 0x180e8ca16: mov qword ptr [rdi + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t820;
    *(uint8_t*)0x7fff001fef0e = t821;
    *(uint8_t*)0x7fff001fef0d = t822;
    *(uint8_t*)0x7fff001fef0c = t823;
    *(uint8_t*)0x7fff001fef0b = t824;
    *(uint8_t*)0x7fff001fef0a = t825;
    *(uint8_t*)0x7fff001fef09 = t826;
    *(uint64_t*)0x7fff001fef08 = v7912;

    // 0x180e8ca42: mov qword ptr [rdi + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7963;

    // 0x180e8ca6c: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t827;
    *(uint8_t*)0x7fff001fef66 = t828;
    *(uint8_t*)0x7fff001fef65 = t829;
    *(uint8_t*)0x7fff001fef64 = t830;
    *(uint8_t*)0x7fff001fef63 = t831;
    *(uint8_t*)0x7fff001fef62 = t832;
    *(uint8_t*)0x7fff001fef61 = t833;
    *(uint64_t*)0x7fff001fef60 = v8007;

    // 0x180e8ca81: mov qword ptr [rdi + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t834;
    *(uint8_t*)0x7fff001fefb6 = t835;
    *(uint8_t*)0x7fff001fefb5 = t836;
    *(uint8_t*)0x7fff001fefb4 = t837;
    *(uint8_t*)0x7fff001fefb3 = t838;
    *(uint8_t*)0x7fff001fefb2 = t839;
    *(uint8_t*)0x7fff001fefb1 = t840;
    *(uint64_t*)0x7fff001fefb0 = v8038;

    // 0x180e8ca9d: mov qword ptr [rdi + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8067;

    // 0x180e8cabc: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t841;
    *(uint8_t*)0x7fff001fefde = t842;
    *(uint8_t*)0x7fff001fefdd = t843;
    *(uint8_t*)0x7fff001fefdc = t844;
    *(uint8_t*)0x7fff001fefdb = t845;
    *(uint8_t*)0x7fff001fefda = t846;
    *(uint8_t*)0x7fff001fefd9 = t847;
    *(uint64_t*)0x7fff001fefd8 = v8092;

    // 0x1804041e1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x41;
    *(uint64_t*)0x7fff001fee38 = 0x1804041e6;

    // 0x1804041ee: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x41;
    *(uint64_t*)0x7fff001feff8 = 0x1804041f3;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t848;
    *(uint8_t*)0x7fff001feff6 = t849;
    *(uint8_t*)0x7fff001feff5 = t850;
    *(uint8_t*)0x7fff001feff4 = t851;
    *(uint8_t*)0x7fff001feff3 = t852;
    *(uint8_t*)0x7fff001feff2 = t853;
    *(uint8_t*)0x7fff001feff1 = t854;
    *(uint64_t*)0x7fff001feff0 = v8225;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t855;
    *(uint8_t*)0x7fff001fefee = t856;
    *(uint8_t*)0x7fff001fefed = t857;
    *(uint8_t*)0x7fff001fefec = t858;
    *(uint8_t*)0x7fff001fefeb = t859;
    *(uint8_t*)0x7fff001fefea = t860;
    *(uint8_t*)0x7fff001fefe9 = t861;
    *(uint64_t*)0x7fff001fefe8 = v8229;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t862;
    *(uint8_t*)0x7fff001fefe6 = t863;
    *(uint8_t*)0x7fff001fefe5 = t864;
    *(uint8_t*)0x7fff001fefe4 = t865;
    *(uint8_t*)0x7fff001fefe3 = t866;
    *(uint8_t*)0x7fff001fefe2 = t867;
    *(uint8_t*)0x7fff001fefe1 = t868;
    *(uint64_t*)0x7fff001fefe0 = v8245;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t869;
    *(uint8_t*)0x7fff001fefde = t870;
    *(uint8_t*)0x7fff001fefdd = t871;
    *(uint8_t*)0x7fff001fefdc = t872;
    *(uint8_t*)0x7fff001fefdb = t873;
    *(uint8_t*)0x7fff001fefda = t874;
    *(uint8_t*)0x7fff001fefd9 = t875;
    *(uint64_t*)0x7fff001fefd8 = v8203;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t876;
    *(uint8_t*)0x7fff001fefd6 = t877;
    *(uint8_t*)0x7fff001fefd5 = t878;
    *(uint8_t*)0x7fff001fefd4 = t879;
    *(uint8_t*)0x7fff001fefd3 = t880;
    *(uint8_t*)0x7fff001fefd2 = t881;
    *(uint8_t*)0x7fff001fefd1 = t882;
    *(uint64_t*)0x7fff001fefd0 = v8237;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0xa7c6ac4496dc2d9d: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t883;
    *(uint8_t*)0xe5698314a34ef734 = t883;

    // 0xa7c6ac4496dc2d9f: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t884;
    *(uint8_t*)0xe5698314a34ef734 = t884;

    // 0xa7c6ac4496dc2da1: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t885;
    *(uint8_t*)0xe5698314a34ef734 = t885;

    // 0xa7c6ac4496dc2da3: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t886;
    *(uint8_t*)0xe5698314a34ef734 = t886;

    // 0xa7c6ac4496dc2da5: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t887;
    *(uint8_t*)0xe5698314a34ef734 = t887;

    // 0xa7c6ac4496dc2da7: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t888;
    *(uint8_t*)0xe5698314a34ef734 = t888;

    // 0xa7c6ac4496dc2da9: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t889;
    *(uint8_t*)0xe5698314a34ef734 = t889;

    // 0xa7c6ac4496dc2dab: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t890;
    *(uint8_t*)0xe5698314a34ef734 = t890;

    // 0xa7c6ac4496dc2dad: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t891;
    *(uint8_t*)0xe5698314a34ef734 = t891;

    // 0xa7c6ac4496dc2daf: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t892;
    *(uint8_t*)0xe5698314a34ef734 = t892;

    // 0xa7c6ac4496dc2db1: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t893;
    *(uint8_t*)0xe5698314a34ef734 = t893;

    // 0xa7c6ac4496dc2db3: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t894;
    *(uint8_t*)0xe5698314a34ef734 = t894;

    // 0xa7c6ac4496dc2db5: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t895;
    *(uint8_t*)0xe5698314a34ef734 = t895;

    // 0xa7c6ac4496dc2db7: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t896;
    *(uint8_t*)0xe5698314a34ef734 = t896;

    // 0xa7c6ac4496dc2db9: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t897;
    *(uint8_t*)0xe5698314a34ef734 = t897;

    // 0xa7c6ac4496dc2dbb: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t898;
    *(uint8_t*)0xe5698314a34ef734 = t898;

    // 0xa7c6ac4496dc2dbd: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t899;
    *(uint8_t*)0xe5698314a34ef734 = t899;

    // 0xa7c6ac4496dc2dbf: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t900;
    *(uint8_t*)0xe5698314a34ef734 = t900;

    // 0xa7c6ac4496dc2dc1: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t901;
    *(uint8_t*)0xe5698314a34ef734 = t901;

    // 0xa7c6ac4496dc2dc3: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t902;
    *(uint8_t*)0xe5698314a34ef734 = t902;

    // 0xa7c6ac4496dc2dc5: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t903;
    *(uint8_t*)0xe5698314a34ef734 = t903;

    // 0xa7c6ac4496dc2dc7: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t904;
    *(uint8_t*)0xe5698314a34ef734 = t904;

    // 0xa7c6ac4496dc2dc9: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t905;
    *(uint8_t*)0xe5698314a34ef734 = t905;

    // 0xa7c6ac4496dc2dcb: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t906;
    *(uint8_t*)0xe5698314a34ef734 = t906;

    // 0xa7c6ac4496dc2dcd: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t907;
    *(uint8_t*)0xe5698314a34ef734 = t907;

    // 0xa7c6ac4496dc2dcf: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t908;
    *(uint8_t*)0xe5698314a34ef734 = t908;

    // 0xa7c6ac4496dc2dd1: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t909;
    *(uint8_t*)0xe5698314a34ef734 = t909;

    // 0xa7c6ac4496dc2dd3: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t910;
    *(uint8_t*)0xe5698314a34ef734 = t910;

    // 0xa7c6ac4496dc2dd5: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t911;
    *(uint8_t*)0xe5698314a34ef734 = t911;

    // 0xa7c6ac4496dc2dd7: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t912;
    *(uint8_t*)0xe5698314a34ef734 = t912;

    // 0xa7c6ac4496dc2dd9: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t913;
    *(uint8_t*)0xe5698314a34ef734 = t913;

    // 0xa7c6ac4496dc2ddb: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t914;
    *(uint8_t*)0xe5698314a34ef734 = t914;

    // 0xa7c6ac4496dc2ddd: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t915;
    *(uint8_t*)0xe5698314a34ef734 = t915;

    // 0xa7c6ac4496dc2ddf: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t916;
    *(uint8_t*)0xe5698314a34ef734 = t916;

    // 0xa7c6ac4496dc2de1: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t917;
    *(uint8_t*)0xe5698314a34ef734 = t917;

    // 0xa7c6ac4496dc2de3: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t918;
    *(uint8_t*)0xe5698314a34ef734 = t918;

    // 0xa7c6ac4496dc2de5: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t919;
    *(uint8_t*)0xe5698314a34ef734 = t919;

    // 0xa7c6ac4496dc2de7: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t920;
    *(uint8_t*)0xe5698314a34ef734 = t920;

    // 0xa7c6ac4496dc2de9: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t921;
    *(uint8_t*)0xe5698314a34ef734 = t921;

    // 0xa7c6ac4496dc2deb: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t922;
    *(uint8_t*)0xe5698314a34ef734 = t922;

    // 0xa7c6ac4496dc2ded: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t923;
    *(uint8_t*)0xe5698314a34ef734 = t923;

    // 0xa7c6ac4496dc2def: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t924;
    *(uint8_t*)0xe5698314a34ef734 = t924;

    // 0xa7c6ac4496dc2df1: add byte ptr [rax], al
    *(uint8_t*)0xe5698314a34ef734 = t925;
    *(uint8_t*)0xe5698314a34ef734 = t925;
```
