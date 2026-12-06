# Devirtualized pseudocode — chain bdll_1803ef249

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ef249` |
| seed | `0xd8ee597bb55b1cf7` |
| insns_emulated | `4000` |
| expected_insns | `1443` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd9115730d8188bfa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1380 |
| raw mem_writes | 6449 |
| stmts after lifting | 2973 |
| constant-only writes before fold | 1357 |
| constant-only writes after fold  | 1357 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 764 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x600000000400
   rdx = 0x4515184dd9098e92
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd9115730d8188bfc
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2973)
    t2 = zext<?>(v3922)
    t3 = (v3927 ^ v3925)
    t4 = (v3929 * v3925)
    t5 = (v3940 >> 0x3c)
    t6 = (v3966 >> 0x28)
    t7 = zext<?>(v3977)
    t8 = (v3970 >> (zext<64>(extract<7:0>(v3942)) & 0x3f))
    t9 = (v3980 ^ v3936)
   t10 = (v3996 ^ v3994)
   t11 = (v3998 * v3994)
   t12 = (v4009 >> 0x3c)
   t13 = (v4018 >> 0x28)
   t14 = zext<?>(v4029)
   t15 = (v4022 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
   t16 = (v4032 ^ v4005)
   t17 = (v4039 * v3994)
   t18 = (v3987 * v3925)
   t19 = (v4046 ^ v4050)
   t20 = (v4061 ^ v4054)
   t21 = (v4083 ^ v4081)
   t22 = (v4085 * v4081)
   t23 = (v4096 >> 0x3c)
   t24 = (v4105 >> 0x28)
   t25 = zext<?>(v4116)
   t26 = (v4109 >> (zext<64>(extract<7:0>(v4098)) & 0x3f))
   t27 = (v4119 ^ v4092)
   t28 = (v4126 * v4081)
   t29 = (v4133 ^ v4050)
   t30 = (v4144 ^ v4137)
   t31 = (v4146 | v4063)
   t32 = concat(0x0, ((v4176 == 1) ? 0x1 : 0x0))
   t33 = (v3923 ^ v4180)
   t34 = (v4182 * v4180)
   t35 = (v4193 >> 0x3c)
   t36 = (v4202 >> 0x28)
   t37 = zext<?>(v4213)
   t38 = (v4206 >> (zext<64>(extract<7:0>(v4195)) & 0x3f))
   t39 = (v4216 ^ v4189)
   t40 = (v4257 * v4180)
   t41 = (v4264 ^ v4050)
   t42 = (v4275 ^ v4268)
   t43 = concat(0x0, ((v4289 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4304)
   t45 = (v3914 * v4305)
   t46 = (v4334 + v4342)
   t47 = (v4375 * v4730)
   t48 = (v4742 + v4750)
   t49 = (v4816 * v4754)
   t50 = (v4902 + v4910)
   t51 = (v5115 ^ v5111)
   t52 = (v5117 * v5111)
   t53 = (v5128 >> 0x3c)
   t54 = (v5156 >> 0x3e)
   t55 = zext<?>(v5169)
   t56 = (v5162 >> (zext<64>(extract<7:0>(v5130)) & 0x3f))
   t57 = (v5172 ^ v5124)
   t58 = (v5179 * v5111)
   t59 = (v5194 ^ v5192)
   t60 = (v5196 * v5192)
   t61 = (v5207 >> 0x3c)
   t62 = (v5216 >> 0x3e)
   t63 = zext<?>(v5227)
   t64 = (v5220 >> (zext<64>(extract<7:0>(v5209)) & 0x3f))
   t65 = (v5230 ^ v5203)
   t66 = (v5246 ^ v5244)
   t67 = (v5248 * v5244)
   t68 = (v5259 >> 0x3c)
   t69 = (v5268 >> 0x3e)
   t70 = zext<?>(v5279)
   t71 = (v5272 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
   t72 = (v5237 * v5192)
   t73 = (v5282 ^ v5255)
   t74 = (v5293 * v5244)
   t75 = (v5300 ^ v5289)
   t76 = (v5313 ^ v5311)
   t77 = (v5315 * v5311)
   t78 = (v5326 >> 0x3c)
   t79 = (v5335 >> 0x3e)
   t80 = zext<?>(v5346)
   t81 = (v5339 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
   t82 = (v5356 ^ v5304)
   t83 = (v5349 ^ v5322)
   t84 = (v5365 * v5311)
   t85 = (v5372 ^ v5289)
   t86 = (v5383 ^ v5376)
   t87 = (v5190 ^ v5289)
   t88 = (v5456 + v5438)
   t89 = (v5385 | v5358)
   t90 = concat(0x0, ((v5478 == 1) ? 0x1 : 0x0))
   t91 = (v5484 ^ v5482)
   t92 = (v5486 * v5482)
   t93 = (v5497 >> 0x3c)
   t94 = (v5506 >> 0x3e)
   t95 = zext<?>(v5517)
   t96 = (v5510 >> (zext<64>(extract<7:0>(v5499)) & 0x3f))
   t97 = (v5520 ^ v5493)
   t98 = (v5527 * v5482)
   t99 = (v5534 ^ v5289)
  t100 = concat(0x0, ((v5553 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v5559)
  t102 = (v5582 ^ v5580)
  t103 = (v5584 * v5580)
  t104 = (v5595 >> 0x3c)
  t105 = (v5604 >> 0x3e)
  t106 = zext<?>(v5615)
  t107 = (v5608 >> (zext<64>(extract<7:0>(v5597)) & 0x3f))
  t108 = (v5618 ^ v5591)
  t109 = (v5634 ^ v5632)
  t110 = (v5636 * v5632)
  t111 = (v5647 >> 0x3c)
  t112 = (v5656 >> 0x3e)
  t113 = zext<?>(v5667)
  t114 = (v5660 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
  t115 = (v5625 * v5580)
  t116 = (v5670 ^ v5643)
  t117 = (v5681 * v5632)
  t118 = (v5458 * v5567)
  t119 = (v5688 ^ v5677)
  t120 = (v5703 ^ v5696)
  t121 = concat(0x0, ((v5717 == 0) ? 0x1 : 0x0))
  t122 = (v5734 ^ v5732)
  t123 = (v5736 * v5732)
  t124 = (v5747 >> 0x3c)
  t125 = (v5756 >> 0x3e)
  t126 = zext<?>(v5767)
  t127 = (v5760 >> (zext<64>(extract<7:0>(v5749)) & 0x3f))
  t128 = (v5770 ^ v5743)
  t129 = (v5777 * v5732)
  t130 = (v5784 ^ v5677)
  t131 = (v5795 ^ v5788)
  t132 = (v5712 | v5797)
  t133 = concat(0x0, ((v5827 == 1) ? 0x1 : 0x0))
  t134 = (v5833 ^ v5831)
  t135 = (v5835 * v5831)
  t136 = (v5846 >> 0x3c)
  t137 = (v5855 >> 0x3e)
  t138 = zext<?>(v5870)
  t139 = (v5863 >> (zext<64>(extract<7:0>(v5848)) & 0x3f))
  t140 = (v5873 ^ v5842)
  t141 = (v5880 * v5831)
  t142 = (v5887 ^ v5677)
  t143 = (v5898 ^ v5891)
  t144 = concat(0x0, ((v5912 == 1) ? 0x1 : 0x0))
  t145 = (v5931 ^ v5929)
  t146 = (v5933 * v5929)
  t147 = (v5944 >> 0x3c)
  t148 = (v5953 >> 0x3e)
  t149 = zext<?>(v5964)
  t150 = (v5957 >> (zext<64>(extract<7:0>(v5946)) & 0x3f))
  t151 = zext<?>(v5974)
  t152 = (v5967 ^ v5940)
  t153 = (v5993 * v5929)
  t154 = (v6000 ^ v5677)
  t155 = (v6022 - v5692)
  t156 = (v6032 + v6024)
  t157 = (v6034 * v5975)
  t158 = (v6042 + v5692)
  t159 = (v6296 - v6046)
  t160 = (v6501 - v6046)
  t161 = (v6503 - v6310)
  t162 = (v6530 + v6522)
  t163 = (v6553 + v6046)
  t164 = (v6568 - v6566)
  t165 = (v6607 ^ v6603)
  t166 = (v6609 * v6603)
  t167 = (v6620 >> 0x3c)
  t168 = (v6629 >> 0x28)
  t169 = zext<?>(v6642)
  t170 = (v6635 >> (zext<64>(extract<7:0>(v6622)) & 0x3f))
  t171 = (v6652 - v6595)
  t172 = (v6645 ^ v6616)
  t173 = (v6662 * v6603)
  t174 = (v6675 ^ v6673)
  t175 = (v6677 * v6673)
  t176 = (v6688 >> 0x3c)
  t177 = (v6697 >> 0x28)
  t178 = zext<?>(v6708)
  t179 = (v6701 >> (zext<64>(extract<7:0>(v6690)) & 0x3f))
  t180 = (v6711 ^ v6684)
  t181 = (v6718 * v6673)
  t182 = (v6725 ^ v6669)
  t183 = (v6736 ^ v6729)
  t184 = (v6747 ^ v6745)
  t185 = (v6749 * v6745)
  t186 = (v6760 >> 0x3c)
  t187 = (v6769 >> 0x28)
  t188 = zext<?>(v6780)
  t189 = (v6773 >> (zext<64>(extract<7:0>(v6762)) & 0x3f))
  t190 = (v6783 ^ v6756)
  t191 = (v6790 * v6745)
  t192 = (v6797 ^ v6669)
  t193 = (v6808 ^ v6801)
  t194 = (v6810 | v6738)
  t195 = concat(extract<63:8>(v6738), ((v6848 == 1) ? 0x1 : 0x0))
  t196 = concat(extract<63:8>(v6738), 0x0)
  t197 = (v6859 ^ v6861)
  t198 = (v6863 * v6861)
  t199 = (v6874 >> 0x3c)
  t200 = (v6883 >> 0x28)
  t201 = zext<?>(v6894)
  t202 = (v6887 >> (zext<64>(extract<7:0>(v6876)) & 0x3f))
  t203 = (v6897 ^ v6870)
  t204 = (v6904 * v6861)
  t205 = (v6911 ^ v6669)
  t206 = concat(0x0, ((v6937 == 1) ? 0x1 : 0x0))
  t207 = (v6605 ^ v6941)
  t208 = (v6943 * v6941)
  t209 = (v6954 >> 0x3c)
  t210 = (v6963 >> 0x28)
  t211 = zext<?>(v6974)
  t212 = (v6967 >> (zext<64>(extract<7:0>(v6956)) & 0x3f))
  t213 = (v6977 ^ v6950)
  t214 = (v6995 * v6941)
  t215 = (v7002 ^ v6669)
  t216 = (v7024 - v6046)
  t217 = (v7026 - v6310)
  t218 = (v7066 + v7058)
  t219 = (v6046 + v2792)
  t220 = (v7076 + v6553)
  t221 = (v7108 + v7100)
  t222 = (v7156 - v7158)
  t223 = (v7177 | v5797)
  t224 = concat(0x0, ((v7184 == 0) ? 0x1 : 0x0))
  t225 = (v7201 * v7154)
  t226 = zext<?>(v7209)
  t227 = concat(extract<63:8>(v7210), (((v5717 == 0) ? 0x1 : 0x0) | ((v7184 == 0) ? 0x1 : 0x0)))
  t228 = zext<?>(v7220)
  t229 = zext<?>(v7225)
  t230 = (v7226 | v6278)
  t231 = (v7244 * v7168)
  t232 = (v7203 - v7158)
  t233 = (v7255 - v7251)
  t234 = (v7168 - v7251)
  t235 = (v7251 + v7158)
  t236 = (v7365 ^ v7392)
  t237 = (v7394 + v7384)
  t238 = (v7409 * v7411)
  t239 = (v7413 + v7384)
  t240 = (v7384 + v7411)
  t241 = (v7433 | v7223)
  t242 = (v7451 - v7444)
  t243 = (v7472 + v7453)
  t244 = (v7474 * v7435)
  t245 = (v7435 * v7425)
  t246 = (v7401 - v7486)
  t247 = (v7417 - v7486)
  t248 = (v7486 + v7500)
  t249 = (v7504 - v7500)
  t250 = (v7425 - v7512)
  t251 = (v7375 + v7512)
  t252 = (v7597 + v7589)
  t253 = (v7651 - v7653)
  t254 = (v7667 * v7653)
  t255 = (v7669 - v7663)
  t256 = (v7643 ^ v7392)
  t257 = (v7663 + v7653)
  t258 = -(v7694)
  t259 = (v7710 - v7653)
  t260 = (v7712 + v7685)
  t261 = (v7813 - v7482)
  t262 = (v7815 + v7823)
  t263 = (v7825 - v7444)
  t264 = (v7835 * v2943)
  t265 = (v7837 + v7815)
  t266 = (v7841 - v7444)
  t267 = (v7482 + v7444)
  t268 = (v7849 - v7865)
  t269 = (v7857 + v7865)
  t270 = (v7897 - v7889)
  t271 = (v7899 + v7811)
  t272 = (v7815 + v7453)
  t273 = (v7915 - v7865)
  t274 = (v7989 + v7981)
  t275 = (v8026 - v7823)
  t276 = (v8043 + v8033)
  t277 = (v8071 | v4063)
  t278 = (v8073 | v4146)
  t279 = concat(extract<63:8>(v8080), ((v8085 == 0) ? 0x1 : 0x0))
  t280 = concat(extract<63:8>(v8080), (((v8085 == 0) ? 0x1 : 0x0) & 0x1))
  t281 = concat(extract<63:8>(v8080), ((((v8085 == 0) ? 0x1 : 0x0) & 0x1) | 0x1))
  t282 = zext<?>(v8104)
  t283 = (v8129 ^ v8127)
  t284 = (v8131 * v8127)
  t285 = (v8142 >> 0x3c)
  t286 = (v8151 >> 0x3e)
  t287 = zext<?>(v8164)
  t288 = (v8157 >> (zext<64>(extract<7:0>(v8144)) & 0x3f))
  t289 = (v8167 ^ v8138)
  t290 = (v8202 ^ v8200)
  t291 = (v8204 * v8200)
  t292 = (v8215 >> 0x3c)
  t293 = (v8224 >> 0x3e)
  t294 = zext<?>(v8237)
  t295 = (v8230 >> (zext<64>(extract<7:0>(v8217)) & 0x3f))
  t296 = (v8193 * v8127)
  t297 = (v8240 ^ v8226)
  t298 = (v8251 * v8200)
  t299 = (v8258 ^ v8247)
  t300 = (v8269 ^ v8262)
  t301 = (v8278 + v8271)
  t302 = zext<?>(v8310)
  t303 = zext<?>(v8313)
  t304 = (v8348 >> 0x15)
  t305 = concat(0x0, (((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v8374)
  t307 = zext<?>(v8383)
  t308 = (v8384 << 0x15)
  t309 = (v8314 | v8388)
  t310 = zext<?>(v8404)
  t311 = (v8437 >> 0x2a)
  t312 = concat(0x0, (((~(v8455) & ~(v8459)) == 1) ? 0x1 : 0x0))
  t313 = concat(0x0, ((v8475 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v8479)
  t315 = zext<?>(v8482)
  t316 = zext<?>(v8490)
  t317 = zext<?>(v8498)
  t318 = zext<?>(v8507)
  t319 = (v8508 << 0x2a)
  t320 = (v8395 & v8519)
  t321 = (v8521 | v8512)
  t322 = zext<?>(v8537)
  t323 = (v8280 >> 0x3f)
  t324 = zext<?>(v8572)
  t325 = concat(0x0, (((~(v8582) & ~(v8586)) == 1) ? 0x1 : 0x0))
  t326 = concat(0x0, (((v8475 == 1) ? 0x1 : 0x0) & (((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0)))
  t327 = concat(0x0, ((((~(v8455) & ~(v8459)) == 1) ? 0x1 : 0x0) | (((v8475 == 1) ? 0x1 : 0x0) & (((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0))))
  t328 = concat(extract<63:8>(v8499), ((v8609 == 1) ? 0x1 : 0x0))
  t329 = concat(extract<63:8>(v8499), (((v8609 == 1) ? 0x1 : 0x0) & ((((~(v8455) & ~(v8459)) == 1) ? 0x1 : 0x0) | (((v8475 == 1) ? 0x1 : 0x0) & (((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0)))))
  t330 = concat(extract<63:8>(v8499), ((((v8609 == 1) ? 0x1 : 0x0) & ((((~(v8455) & ~(v8459)) == 1) ? 0x1 : 0x0) | (((v8475 == 1) ? 0x1 : 0x0) & (((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0)))) | (((~(v8582) & ~(v8586)) == 1) ? 0x1 : 0x0)))
  t331 = concat(extract<63:8>(v8499), (((((v8609 == 1) ? 0x1 : 0x0) & ((((~(v8455) & ~(v8459)) == 1) ? 0x1 : 0x0) | (((v8475 == 1) ? 0x1 : 0x0) & (((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0)))) | (((~(v8582) & ~(v8586)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8565)))
  t332 = zext<?>(v8635)
  t333 = (v8636 << 0x3f)
  t334 = ((extract<0:0>((v8528 >> 0x3f)) == 0) ? v8528 : (v8528 & (v8528 - 0x8000000000000000)))
  t335 = (v8646 | v8638)
  t336 = (v8664 | v5719)
  t337 = (v8666 | v7186)
  t338 = (v8680 * v8648)
  t339 = (v8686 * v8648)
  t340 = (v8688 + v8290)
  t341 = (v8719 * v8712)
  t342 = (v8727 + v8682)
  t343 = (v8739 - v8741)
  t344 = (v8783 | v8765)
  t345 = (v8743 * v8785)
  t346 = (v8792 + v8741)
  t347 = (v8815 - v8817)
  t348 = (v8819 * v8785)
  t349 = (v8827 + v8817)
  t350 = (v8850 ^ v8262)
  t351 = (v8859 + v8852)
  t352 = (v8890 * v8871)
  t353 = zext<?>(v8896)
  t354 = zext<?>(v8901)
  t355 = (v8909 >> 0x15)
  t356 = concat(0x0, (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v8935)
  t358 = zext<?>(v8944)
  t359 = (v8945 << 0x15)
  t360 = (v8902 | v8955)
  t361 = zext<?>(v8969)
  t362 = (v8979 >> 0x2a)
  t363 = concat(0x0, (((~(v8997) & ~(v9001)) == 1) ? 0x1 : 0x0))
  t364 = concat(0x0, ((v9034 == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v9038)
  t366 = zext<?>(v9041)
  t367 = zext<?>(v9049)
  t368 = zext<?>(v9057)
  t369 = (v8962 & v9066)
  t370 = zext<?>(v9075)
  t371 = zext<?>(v9084)
  t372 = (v9076 << 0x2a)
  t373 = (v9068 | v9092)
  t374 = (v8861 >> 0x3f)
  t375 = zext<?>(v9113)
  t376 = concat(extract<63:8>(v9233), (((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0))
  t377 = concat(0x0, (((v9034 == 1) ? 0x1 : 0x0) & (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0)))
  t378 = concat(0x0, ((((~(v8997) & ~(v9001)) == 1) ? 0x1 : 0x0) | (((v9034 == 1) ? 0x1 : 0x0) & (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0))))
  t379 = concat(0x0, ((v9267 == 1) ? 0x1 : 0x0))
  t380 = concat(0x0, (((v9267 == 1) ? 0x1 : 0x0) & ((((~(v8997) & ~(v9001)) == 1) ? 0x1 : 0x0) | (((v9034 == 1) ? 0x1 : 0x0) & (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0)))))
  t381 = concat(0x0, ((((v9267 == 1) ? 0x1 : 0x0) & ((((~(v8997) & ~(v9001)) == 1) ? 0x1 : 0x0) | (((v9034 == 1) ? 0x1 : 0x0) & (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0)))) | (((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0)))
  t382 = concat(0x0, (((((v9267 == 1) ? 0x1 : 0x0) & ((((~(v8997) & ~(v9001)) == 1) ? 0x1 : 0x0) | (((v9034 == 1) ? 0x1 : 0x0) & (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0)))) | (((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v9106)))
  t383 = zext<?>(v9293)
  t384 = (v9294 << 0x3f)
  t385 = ((extract<0:0>((v9099 >> 0x3f)) == 0) ? v9099 : (v9099 & (v9099 - 0x8000000000000000)))
  t386 = (v9304 | v9296)
  t387 = (v9313 * v9306)
  t388 = (v9319 - v8892)
  t389 = (v9321 + v9315)
  t390 = (v9337 + v6004)
  t391 = (v9347 - v5438)
  t392 = (v9339 + v9349)
  t393 = (v9357 * v9365)
  t394 = (v9349 - v9367)
  t395 = (v9371 - v2792)
  t396 = (v9398 + v9390)
  t397 = (v9414 * v5560)
  t398 = (v9420 + v9416)
  t399 = (v9422 * v9365)
  t400 = (v9416 - v9430)
  t401 = (v9442 + v9434)
  t402 = (v9434 - v9454)
  t403 = (v9466 + v9458)
  t404 = (v9329 * v9365)
  t405 = (v9491 - v8892)
  t406 = (v9493 - v9487)
  t407 = (v9511 - v8892)
  t408 = (v9523 - v9519)
  t409 = (v9531 - v9487)
  t410 = (v9539 + v9547)
  t411 = (v8892 + v3787)
  t412 = (v9557 + v9487)
  t413 = (v9501 - v9519)
  t414 = (v9565 + v9519)
  t415 = (v9670 - v9668)
  t416 = (v9680 * v9682)
  t417 = (v9682 * v9672)
  t418 = (v9692 * v9668)
  t419 = (v9694 - v9688)
  t420 = (v9698 * v5975)
  t421 = (v9668 + v9688)
  t422 = (v9672 - v9688)
  t423 = (v9710 + v9706)
  t424 = (v9718 - v9706)
  t425 = (v9742 + v9726)
  t426 = (v9775 + v9767)
  t427 = (v9367 + v5438)
  t428 = (v9799 - v9785)
  t429 = (v9827 + v9825)
  t430 = (v9785 + v9837)
  t431 = (v9841 + v9839)
  t432 = (v9873 + v9865)
  t433 = (v9958 + v9950)
  t434 = (v9980 + v9972)
  t435 = (v10002 + v9994)
  t436 = (v9684 + v2831)
  t437 = (v10016 + v9430)
  t438 = (v10024 + v9454)
  t439 = (v10064 + v7135)
  t440 = (v10080 + v10072)
  t441 = (v10212 * v10210)
  t442 = (v10218 >> 0x20)
  t443 = (v10227 >> 0x3c)
  t444 = (v10220 >> (zext<64>(extract<7:0>(v10229)) & 0x3f))
  t445 = (v10236 ^ v10214)
  t446 = (v10245 * v10210)
  t447 = (v10252 ^ v10124)
  t448 = (v10263 * v10256)
  t449 = (v10269 ^ v10124)
  t450 = (v10271 ^ v10265)
  t451 = (v10285 * v10256)
  t452 = (v10291 - v10287)
  t453 = extract<63:56>(v2059)
  t454 = extract<55:48>(v2059)
  t455 = extract<47:40>(v2059)
  t456 = extract<39:32>(v2059)
  t457 = extract<31:24>(v2059)
  t458 = extract<23:16>(v2059)
  t459 = extract<15:8>(v2059)
  t460 = extract<63:56>(v2050)
  t461 = extract<55:48>(v2050)
  t462 = extract<47:40>(v2050)
  t463 = extract<39:32>(v2050)
  t464 = extract<31:24>(v2050)
  t465 = extract<23:16>(v2050)
  t466 = extract<15:8>(v2050)
  t467 = extract<63:56>(v2056)
  t468 = extract<55:48>(v2056)
  t469 = extract<47:40>(v2056)
  t470 = extract<39:32>(v2056)
  t471 = extract<31:24>(v2056)
  t472 = extract<23:16>(v2056)
  t473 = extract<15:8>(v2056)
  t474 = extract<63:56>(v2048)
  t475 = extract<55:48>(v2048)
  t476 = extract<47:40>(v2048)
  t477 = extract<39:32>(v2048)
  t478 = extract<31:24>(v2048)
  t479 = extract<23:16>(v2048)
  t480 = extract<15:8>(v2048)
  t481 = extract<63:56>(v2049)
  t482 = extract<55:48>(v2049)
  t483 = extract<47:40>(v2049)
  t484 = extract<39:32>(v2049)
  t485 = extract<31:24>(v2049)
  t486 = extract<23:16>(v2049)
  t487 = extract<15:8>(v2049)
  t488 = extract<63:56>(v2055)
  t489 = extract<55:48>(v2055)
  t490 = extract<47:40>(v2055)
  t491 = extract<39:32>(v2055)
  t492 = extract<31:24>(v2055)
  t493 = extract<23:16>(v2055)
  t494 = extract<15:8>(v2055)
  t495 = extract<63:56>(v2054)
  t496 = extract<55:48>(v2054)
  t497 = extract<47:40>(v2054)
  t498 = extract<39:32>(v2054)
  t499 = extract<31:24>(v2054)
  t500 = extract<23:16>(v2054)
  t501 = extract<15:8>(v2054)
  t502 = extract<63:56>(v2051)
  t503 = extract<55:48>(v2051)
  t504 = extract<47:40>(v2051)
  t505 = extract<39:32>(v2051)
  t506 = extract<31:24>(v2051)
  t507 = extract<23:16>(v2051)
  t508 = extract<15:8>(v2051)
  t509 = extract<63:56>(v2247)
  t510 = extract<55:48>(v2247)
  t511 = extract<47:40>(v2247)
  t512 = extract<39:32>(v2247)
  t513 = extract<31:24>(v2247)
  t514 = extract<23:16>(v2247)
  t515 = extract<15:8>(v2247)
  t516 = extract<63:56>(v2058)
  t517 = extract<55:48>(v2058)
  t518 = extract<47:40>(v2058)
  t519 = extract<39:32>(v2058)
  t520 = extract<31:24>(v2058)
  t521 = extract<23:16>(v2058)
  t522 = extract<15:8>(v2058)
  t523 = extract<63:56>(v2053)
  t524 = extract<55:48>(v2053)
  t525 = extract<47:40>(v2053)
  t526 = extract<39:32>(v2053)
  t527 = extract<31:24>(v2053)
  t528 = extract<23:16>(v2053)
  t529 = extract<15:8>(v2053)
  t530 = extract<63:56>(v2057)
  t531 = extract<55:48>(v2057)
  t532 = extract<47:40>(v2057)
  t533 = extract<39:32>(v2057)
  t534 = extract<31:24>(v2057)
  t535 = extract<23:16>(v2057)
  t536 = extract<15:8>(v2057)
  t537 = extract<63:56>(v2805)
  t538 = extract<55:48>(v2805)
  t539 = extract<47:40>(v2805)
  t540 = extract<39:32>(v2805)
  t541 = extract<31:24>(v2805)
  t542 = extract<23:16>(v2805)
  t543 = extract<15:8>(v2805)
  t544 = extract<63:56>(v2818)
  t545 = extract<55:48>(v2818)
  t546 = extract<47:40>(v2818)
  t547 = extract<39:32>(v2818)
  t548 = extract<31:24>(v2818)
  t549 = extract<23:16>(v2818)
  t550 = extract<15:8>(v2818)
  t551 = extract<63:56>(v2910)
  t552 = extract<55:48>(v2910)
  t553 = extract<47:40>(v2910)
  t554 = extract<39:32>(v2910)
  t555 = extract<31:24>(v2910)
  t556 = extract<23:16>(v2910)
  t557 = extract<15:8>(v2910)
  t558 = extract<63:56>(v2943)
  t559 = extract<55:48>(v2943)
  t560 = extract<47:40>(v2943)
  t561 = extract<39:32>(v2943)
  t562 = extract<31:24>(v2943)
  t563 = extract<23:16>(v2943)
  t564 = extract<15:8>(v2943)
  t565 = extract<63:56>(v2958)
  t566 = extract<55:48>(v2958)
  t567 = extract<47:40>(v2958)
  t568 = extract<39:32>(v2958)
  t569 = extract<31:24>(v2958)
  t570 = extract<23:16>(v2958)
  t571 = extract<15:8>(v2958)
  t572 = extract<31:0>(v2051)
  t573 = extract<63:56>(v2974)
  t574 = extract<55:48>(v2974)
  t575 = extract<47:40>(v2974)
  t576 = extract<39:32>(v2974)
  t577 = extract<63:56>(v3002)
  t578 = extract<55:48>(v3002)
  t579 = extract<47:40>(v3002)
  t580 = extract<39:32>(v3002)
  t581 = extract<31:24>(v3002)
  t582 = extract<23:16>(v3002)
  t583 = extract<15:8>(v3002)
  t584 = extract<63:56>(v3015)
  t585 = extract<55:48>(v3015)
  t586 = extract<47:40>(v3015)
  t587 = extract<39:32>(v3015)
  t588 = extract<31:24>(v3015)
  t589 = extract<23:16>(v3015)
  t590 = extract<15:8>(v3015)
  t591 = extract<63:56>(v3041)
  t592 = extract<55:48>(v3041)
  t593 = extract<47:40>(v3041)
  t594 = extract<39:32>(v3041)
  t595 = extract<31:24>(v3041)
  t596 = extract<23:16>(v3041)
  t597 = extract<15:8>(v3041)
  t598 = extract<63:56>(v2971)
  t599 = extract<55:48>(v2971)
  t600 = extract<47:40>(v2971)
  t601 = extract<39:32>(v2971)
  t602 = extract<31:24>(v2971)
  t603 = extract<23:16>(v2971)
  t604 = extract<15:8>(v2971)
  t605 = extract<63:56>(v3366)
  t606 = extract<55:48>(v3366)
  t607 = extract<47:40>(v3366)
  t608 = extract<39:32>(v3366)
  t609 = extract<31:24>(v3366)
  t610 = extract<23:16>(v3366)
  t611 = extract<15:8>(v3366)
  t612 = extract<63:56>(v2987)
  t613 = extract<55:48>(v2987)
  t614 = extract<47:40>(v2987)
  t615 = extract<39:32>(v2987)
  t616 = extract<31:24>(v2987)
  t617 = extract<23:16>(v2987)
  t618 = extract<15:8>(v2987)
  t619 = extract<31:0>(v3366)
  t620 = extract<31:0>(v3942)
  t621 = extract<31:0>(v4011)
  t622 = extract<63:56>(v4063)
  t623 = extract<55:48>(v4063)
  t624 = extract<47:40>(v4063)
  t625 = extract<39:32>(v4063)
  t626 = extract<31:24>(v4063)
  t627 = extract<23:16>(v4063)
  t628 = extract<15:8>(v4063)
  t629 = extract<31:0>(v4098)
  t630 = extract<63:56>(v4146)
  t631 = extract<55:48>(v4146)
  t632 = extract<47:40>(v4146)
  t633 = extract<39:32>(v4146)
  t634 = extract<31:24>(v4146)
  t635 = extract<23:16>(v4146)
  t636 = extract<15:8>(v4146)
  t637 = extract<31:0>(v4195)
  t638 = extract<63:56>(v4284)
  t639 = extract<55:48>(v4284)
  t640 = extract<47:40>(v4284)
  t641 = extract<39:32>(v4284)
  t642 = extract<31:24>(v4284)
  t643 = extract<23:16>(v4284)
  t644 = extract<15:8>(v4284)
  t645 = (extract<31:0>(v4302) & extract<31:0>(v4178))
  t646 = extract<63:56>(v4730)
  t647 = extract<55:48>(v4730)
  t648 = extract<47:40>(v4730)
  t649 = extract<39:32>(v4730)
  t650 = extract<31:24>(v4304)
  t651 = extract<23:16>(v4304)
  t652 = extract<15:8>(v4304)
  t653 = extract<31:0>(v5130)
  t654 = extract<31:0>(v5209)
  t655 = extract<31:0>(v5261)
  t656 = extract<31:0>(v5328)
  t657 = extract<63:56>(v5438)
  t658 = extract<55:48>(v5438)
  t659 = extract<47:40>(v5438)
  t660 = extract<39:32>(v5438)
  t661 = extract<31:24>(v5438)
  t662 = extract<23:16>(v5438)
  t663 = extract<15:8>(v5438)
  t664 = extract<31:0>(v5499)
  t665 = (v5538 - v5545)
  t666 = (extract<31:0>(v5557) & extract<31:0>(v5480))
  t667 = extract<63:56>(v5560)
  t668 = extract<55:48>(v5560)
  t669 = extract<47:40>(v5560)
  t670 = extract<39:32>(v5560)
  t671 = extract<31:24>(v5559)
  t672 = extract<23:16>(v5559)
  t673 = extract<15:8>(v5559)
  t674 = extract<31:0>(v5597)
  t675 = extract<31:0>(v5649)
  t676 = extract<31:0>(v5749)
  t677 = extract<63:56>(v5797)
  t678 = extract<55:48>(v5797)
  t679 = extract<47:40>(v5797)
  t680 = extract<39:32>(v5797)
  t681 = extract<31:24>(v5797)
  t682 = extract<23:16>(v5797)
  t683 = extract<15:8>(v5797)
  t684 = extract<31:0>(v5848)
  t685 = extract<63:56>(v5907)
  t686 = extract<55:48>(v5907)
  t687 = extract<47:40>(v5907)
  t688 = extract<39:32>(v5907)
  t689 = extract<31:24>(v5907)
  t690 = extract<23:16>(v5907)
  t691 = extract<15:8>(v5907)
  t692 = extract<31:0>(v5946)
  t693 = (extract<31:0>(v5927) & extract<31:0>(v5829))
  t694 = extract<63:56>(v5975)
  t695 = extract<55:48>(v5975)
  t696 = extract<47:40>(v5975)
  t697 = extract<39:32>(v5975)
  t698 = extract<31:24>(v5974)
  t699 = extract<23:16>(v5974)
  t700 = extract<15:8>(v5974)
  t701 = extract<63:56>(v6004)
  t702 = extract<55:48>(v6004)
  t703 = extract<47:40>(v6004)
  t704 = extract<39:32>(v6004)
  t705 = extract<31:24>(v6004)
  t706 = extract<23:16>(v6004)
  t707 = extract<15:8>(v6004)
  t708 = extract<63:56>(v6310)
  t709 = extract<55:48>(v6310)
  t710 = extract<47:40>(v6310)
  t711 = extract<39:32>(v6310)
  t712 = extract<31:24>(v6310)
  t713 = extract<23:16>(v6310)
  t714 = extract<15:8>(v6310)
  t715 = extract<63:56>(v6553)
  t716 = extract<55:48>(v6553)
  t717 = extract<47:40>(v6553)
  t718 = extract<39:32>(v6553)
  t719 = extract<31:24>(v6553)
  t720 = extract<23:16>(v6553)
  t721 = extract<15:8>(v6553)
  t722 = extract<31:0>(v6622)
  t723 = extract<31:0>(v6690)
  t724 = extract<31:0>(v6762)
  t725 = extract<31:0>(v6876)
  t726 = (v6915 - v6922)
  t727 = extract<31:0>(v6956)
  t728 = extract<63:56>(v7006)
  t729 = extract<55:48>(v7006)
  t730 = extract<47:40>(v7006)
  t731 = extract<39:32>(v7006)
  t732 = extract<31:24>(v7006)
  t733 = extract<23:16>(v7006)
  t734 = extract<15:8>(v7006)
  t735 = extract<63:56>(v7135)
  t736 = extract<55:48>(v7135)
  t737 = extract<47:40>(v7135)
  t738 = extract<39:32>(v7135)
  t739 = extract<31:24>(v7135)
  t740 = extract<23:16>(v7135)
  t741 = extract<15:8>(v7135)
  t742 = extract<31:0>(v7207)
  t743 = (((v5717 == 0) ? 0x1 : 0x0) | ((v7184 == 0) ? 0x1 : 0x0))
  t744 = zext<?>(v7219)
  t745 = (v7220 & v5559)
  t746 = extract<63:56>(v7226)
  t747 = extract<55:48>(v7226)
  t748 = extract<47:40>(v7226)
  t749 = extract<39:32>(v7226)
  t750 = extract<31:24>(v7225)
  t751 = extract<23:16>(v7225)
  t752 = extract<15:8>(v7225)
  t753 = extract<63:56>(v7333)
  t754 = extract<55:48>(v7333)
  t755 = extract<47:40>(v7333)
  t756 = extract<39:32>(v7333)
  t757 = extract<31:24>(v7333)
  t758 = extract<23:16>(v7333)
  t759 = extract<15:8>(v7333)
  t760 = extract<63:56>(v7453)
  t761 = extract<55:48>(v7453)
  t762 = extract<47:40>(v7453)
  t763 = extract<39:32>(v7453)
  t764 = extract<31:24>(v7453)
  t765 = extract<23:16>(v7453)
  t766 = extract<15:8>(v7453)
  t767 = extract<63:56>(v7613)
  t768 = extract<55:48>(v7613)
  t769 = extract<47:40>(v7613)
  t770 = extract<39:32>(v7613)
  t771 = extract<31:24>(v7613)
  t772 = extract<23:16>(v7613)
  t773 = extract<15:8>(v7613)
  t774 = extract<63:56>(v7792)
  t775 = extract<55:48>(v7792)
  t776 = extract<47:40>(v7792)
  t777 = extract<39:32>(v7792)
  t778 = extract<31:24>(v7792)
  t779 = extract<23:16>(v7792)
  t780 = extract<15:8>(v7792)
  t781 = extract<63:56>(v8005)
  t782 = extract<55:48>(v8005)
  t783 = extract<47:40>(v8005)
  t784 = extract<39:32>(v8005)
  t785 = extract<31:24>(v8005)
  t786 = extract<23:16>(v8005)
  t787 = extract<15:8>(v8005)
  t788 = ((((v8085 == 0) ? 0x1 : 0x0) & 0x1) | 0x1)
  t789 = zext<?>(v8103)
  t790 = extract<31:0>(v8144)
  t791 = extract<63:56>(v8174)
  t792 = extract<55:48>(v8174)
  t793 = extract<47:40>(v8174)
  t794 = extract<39:32>(v8174)
  t795 = extract<31:24>(v8174)
  t796 = extract<23:16>(v8174)
  t797 = extract<15:8>(v8174)
  t798 = extract<31:0>(v8217)
  t799 = extract<31:0>((v8280 + v8290))
  t800 = (v8310 & 0x1fffff)
  t801 = (0x1ff000 - v8313)
  t802 = (extract<31:0>(v8350) + extract<31:0>(v8372))
  t803 = extract<31:0>((v8375 + v8323))
  t804 = (v8383 & 0x1fffff)
  t805 = (0x1ff800 - v8404)
  t806 = (v8374 & 0x1fffff)
  t807 = extract<31:0>(v8477)
  t808 = (v8479 & extract<31:0>(v8372))
  t809 = (v8482 | extract<31:0>(v8461))
  t810 = (v8490 + extract<31:0>(v8439))
  t811 = extract<31:0>((v8499 + v8414))
  t812 = (v8507 & 0x1fffff)
  t813 = extract<31:0>(v8565)
  t814 = (0x1f - v8537)
  t815 = (v8498 & 0x1fffff)
  t816 = (((((v8609 == 1) ? 0x1 : 0x0) & ((((~(v8455) & ~(v8459)) == 1) ? 0x1 : 0x0) | (((v8475 == 1) ? 0x1 : 0x0) & (((~(v8366) & ~(v8370)) == 1) ? 0x1 : 0x0)))) | (((~(v8582) & ~(v8586)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8565))
  t817 = zext<?>(v8634)
  t818 = extract<63:56>(v8796)
  t819 = extract<55:48>(v8796)
  t820 = extract<47:40>(v8796)
  t821 = extract<39:32>(v8796)
  t822 = extract<31:24>(v8796)
  t823 = extract<23:16>(v8796)
  t824 = extract<15:8>(v8796)
  t825 = extract<63:56>(v8831)
  t826 = extract<55:48>(v8831)
  t827 = extract<47:40>(v8831)
  t828 = extract<39:32>(v8831)
  t829 = extract<31:24>(v8831)
  t830 = extract<23:16>(v8831)
  t831 = extract<15:8>(v8831)
  t832 = extract<31:0>((v8861 + v8290))
  t833 = (v8896 & 0x1fffff)
  t834 = (0x1ff000 - v8901)
  t835 = (extract<31:0>(v8911) + extract<31:0>(v8933))
  t836 = (0x3fff800 + v8935)
  t837 = (v8944 & 0x1fffff)
  t838 = (0x1ff800 - v8969)
  t839 = (v8935 & 0x1fffff)
  t840 = extract<31:0>(v9036)
  t841 = (v9038 & extract<31:0>(v8933))
  t842 = (v9041 | extract<31:0>(v9003))
  t843 = (v9049 + extract<31:0>(v8981))
  t844 = (0x1f + v9057)
  t845 = (0x1fffff & v9075)
  t846 = extract<31:0>(v9106)
  t847 = (0x1f - v9084)
  t848 = extract<63:56>(v9131)
  t849 = extract<55:48>(v9131)
  t850 = extract<47:40>(v9131)
  t851 = extract<39:32>(v9131)
  t852 = extract<31:24>(v9131)
  t853 = extract<23:16>(v9131)
  t854 = extract<15:8>(v9131)
  t855 = extract<63:56>(v9144)
  t856 = extract<55:48>(v9144)
  t857 = extract<47:40>(v9144)
  t858 = extract<39:32>(v9144)
  t859 = extract<31:24>(v9144)
  t860 = extract<23:16>(v9144)
  t861 = extract<15:8>(v9144)
  t862 = extract<63:56>(v9157)
  t863 = extract<55:48>(v9157)
  t864 = extract<47:40>(v9157)
  t865 = extract<39:32>(v9157)
  t866 = extract<31:24>(v9157)
  t867 = extract<23:16>(v9157)
  t868 = extract<15:8>(v9157)
  t869 = extract<63:56>(v9170)
  t870 = extract<55:48>(v9170)
  t871 = extract<47:40>(v9170)
  t872 = extract<39:32>(v9170)
  t873 = extract<31:24>(v9170)
  t874 = extract<23:16>(v9170)
  t875 = extract<15:8>(v9170)
  t876 = extract<63:56>(v9183)
  t877 = extract<55:48>(v9183)
  t878 = extract<47:40>(v9183)
  t879 = extract<39:32>(v9183)
  t880 = extract<31:24>(v9183)
  t881 = extract<23:16>(v9183)
  t882 = extract<15:8>(v9183)
  t883 = extract<63:56>(v9196)
  t884 = extract<55:48>(v9196)
  t885 = extract<47:40>(v9196)
  t886 = extract<39:32>(v9196)
  t887 = extract<31:24>(v9196)
  t888 = extract<23:16>(v9196)
  t889 = extract<15:8>(v9196)
  t890 = extract<63:56>(v8731)
  t891 = extract<55:48>(v8731)
  t892 = extract<47:40>(v8731)
  t893 = extract<39:32>(v8731)
  t894 = extract<31:24>(v8731)
  t895 = extract<23:16>(v8731)
  t896 = extract<15:8>(v8731)
  t897 = extract<63:56>(v9220)
  t898 = extract<55:48>(v9220)
  t899 = extract<47:40>(v9220)
  t900 = extract<39:32>(v9220)
  t901 = extract<31:24>(v9220)
  t902 = extract<23:16>(v9220)
  t903 = extract<15:8>(v9220)
  t904 = extract<63:56>(v9233)
  t905 = extract<55:48>(v9233)
  t906 = extract<47:40>(v9233)
  t907 = extract<39:32>(v9233)
  t908 = extract<31:24>(v9233)
  t909 = extract<23:16>(v9233)
  t910 = extract<15:8>(v9233)
  t911 = (v9057 & 0x1fffff)
  t912 = (((((v9267 == 1) ? 0x1 : 0x0) & ((((~(v8997) & ~(v9001)) == 1) ? 0x1 : 0x0) | (((v9034 == 1) ? 0x1 : 0x0) & (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0)))) | (((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v9106))
  t913 = zext<?>(v9292)
  t914 = extract<63:56>(v9371)
  t915 = extract<55:48>(v9371)
  t916 = extract<47:40>(v9371)
  t917 = extract<39:32>(v9371)
  t918 = extract<31:24>(v9371)
  t919 = extract<23:16>(v9371)
  t920 = extract<15:8>(v9371)
  t921 = extract<63:56>(v9647)
  t922 = extract<55:48>(v9647)
  t923 = extract<47:40>(v9647)
  t924 = extract<39:32>(v9647)
  t925 = extract<31:24>(v9647)
  t926 = extract<23:16>(v9647)
  t927 = extract<15:8>(v9647)
  t928 = extract<63:56>(v9746)
  t929 = extract<55:48>(v9746)
  t930 = extract<47:40>(v9746)
  t931 = extract<39:32>(v9746)
  t932 = extract<31:24>(v9746)
  t933 = extract<23:16>(v9746)
  t934 = extract<15:8>(v9746)
  t935 = extract<63:56>(v9887)
  t936 = extract<55:48>(v9887)
  t937 = extract<47:40>(v9887)
  t938 = extract<39:32>(v9887)
  t939 = extract<31:24>(v9887)
  t940 = extract<23:16>(v9887)
  t941 = extract<15:8>(v9887)
  t942 = extract<63:56>(v10160)
  t943 = extract<55:48>(v10160)
  t944 = extract<47:40>(v10160)
  t945 = extract<39:32>(v10160)
  t946 = extract<31:24>(v10160)
  t947 = extract<23:16>(v10160)
  t948 = extract<15:8>(v10160)
  t949 = (vip_ctx_200 + extract<7:0>(v10208))
  t950 = ((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t951 = (((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t952 = ((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t953 = (((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t954 = ((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t955 = (((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t956 = ((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t957 = (((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t958 = ((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t959 = (((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t960 = ((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t961 = (((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t962 = ((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t963 = (((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t964 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t965 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t966 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t967 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t968 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t969 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t970 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t971 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t972 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t973 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t974 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t975 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t976 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t977 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t978 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t979 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t980 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t981 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t982 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t983 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t984 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t985 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t986 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t987 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t988 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
  t989 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208)) + extract<7:0>(v10208))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800ab9d0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e4a2f9: mov rbp, rsp
    rbp = v2770;

    // 0x180e4a303: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e4a30e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180e4a317: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e4a323: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180e4a33b: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180e4a343: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180e4a376: mov rax, rdi
    rax = v2882;

    // 0x180e4a389: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180e4a392: imul rdx, r9
    rdx = v2902;

    // 0x180e4a39c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180e4a3b4: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x180e4a3c3: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180e4a3cb: mov eax, dword ptr [r12 + 0xc8]
    rax = t1;

    // 0x180e4a3da: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2247;

    // 0x180e4a3ee: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x180e4a3fa: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x180e4a406: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180e4a412: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180e4a43c: mov rsi, rdi
    rsi = v2882;

    // 0x180e4a44f: imul r8, r9
    r8 = v3088;

    // 0x180e4a474: mov rdx, rdi
    rdx = v2882;

    // 0x180e4a487: imul rsi, r9
    rsi = v3150;

    // 0x180e4a4ac: mov rdx, rdi
    rdx = v2882;

    // 0x180e4a4bf: imul rsi, r9
    rsi = v3212;

    // 0x180e4a4e4: mov rdx, rdi
    rdx = v2882;

    // 0x180e4a4f7: imul rsi, r9
    rsi = v3274;

    // 0x180e4a51c: mov rdx, rdi
    rdx = v2882;

    // 0x180e4a52f: imul rsi, r9
    rsi = v3336;

    // 0x180e4a543: mov r8, qword ptr [rbp - 0x50]
    r8 = v2805;

    // 0x180e4a558: mov rdx, rdi
    rdx = v2882;

    // 0x180e4a56b: imul rsi, r9
    rsi = v3400;

    // 0x180e4a590: mov rdx, rdi
    rdx = v2882;

    // 0x180e4a5a3: imul rsi, r9
    rsi = v3462;

    // 0x180e4a5c8: mov rcx, rdi
    rcx = v2882;

    // 0x180e4a5db: imul rdx, r9
    rdx = v3524;

    // 0x180e4a600: mov rcx, rdi
    rcx = v2882;

    // 0x180e4a613: imul rdx, r9
    rdx = v3594;

    // 0x180e4a638: mov rax, rdi
    rax = v2882;

    // 0x180e4a64b: imul rcx, r9
    rcx = v3664;

    // 0x180e4a686: mov rdx, rbx
    rdx = v2848;

    // 0x180e4a6a4: imul rdi, r9
    rdi = v3773;

    // 0x180e4a6f0: mov rcx, r13
    rcx = v2850;

    // 0x180e4a71c: mov r13d, r8d
    r13 = t2;

    // 0x180e4a729: mov rsi, r13
    rsi = v3923;

    // 0x180e4a72c: xor rsi, r10
    rsi = t3;

    // 0x180e4a72f: imul rsi, r10
    rsi = t4;

    // 0x180e4a733: mov rax, rsi
    rax = v3936;

    // 0x180e4a736: shr rax, 0x3c
    rax = t5;

    // 0x180e4a745: mov r9, rsi
    r9 = v3936;

    // 0x180e4a74b: shr r9, cl
    r9 = t6;

    // 0x180e4a74e: mov ecx, eax
    rcx = t7;

    // 0x180e4a750: shr r9, cl
    r9 = t8;

    // 0x180e4a753: xor r9, rsi
    r9 = t9;

    // 0x180e4a760: mov rdx, r13
    rdx = v3923;

    // 0x180e4a763: xor rdx, rsi
    rdx = t10;

    // 0x180e4a766: imul rdx, rsi
    rdx = t11;

    // 0x180e4a76a: mov r8, rdx
    r8 = v4005;

    // 0x180e4a76d: shr r8, 0x3c
    r8 = t12;

    // 0x180e4a771: mov rax, rdx
    rax = v4005;

    // 0x180e4a777: shr rax, cl
    rax = t13;

    // 0x180e4a77a: mov ecx, r8d
    rcx = t14;

    // 0x180e4a77d: shr rax, cl
    rax = t15;

    // 0x180e4a780: xor rax, rdx
    rax = t16;

    // 0x180e4a783: imul rax, rsi
    rax = t17;

    // 0x180e4a787: imul r9, r10
    r9 = t18;

    // 0x180e4a78b: xor rax, r9
    rax = t19;

    // 0x180e4a798: xor rdx, rax
    rdx = t20;

    // 0x180e4a7ac: mov rsi, r13
    rsi = v3923;

    // 0x180e4a7af: xor rsi, r10
    rsi = t21;

    // 0x180e4a7b2: imul rsi, r10
    rsi = t22;

    // 0x180e4a7b6: mov rax, rsi
    rax = v4092;

    // 0x180e4a7b9: shr rax, 0x3c
    rax = t23;

    // 0x180e4a7bd: mov r8, rsi
    r8 = v4092;

    // 0x180e4a7c3: shr r8, cl
    r8 = t24;

    // 0x180e4a7c6: mov ecx, eax
    rcx = t25;

    // 0x180e4a7c8: shr r8, cl
    r8 = t26;

    // 0x180e4a7cb: xor r8, rsi
    r8 = t27;

    // 0x180e4a7ce: imul r8, r10
    r8 = t28;

    // 0x180e4a7d2: xor r8, r9
    r8 = t29;

    // 0x180e4a7df: xor rax, r8
    rax = t30;

    // 0x180e4a7eb: or rax, rdx
    rax = t31;

    // 0x180e4a7ee: sete sil
    rsi = t32;

    // 0x180e4a7fc: xor r13, rdx
    r13 = t33;

    // 0x180e4a7ff: imul r13, rdx
    r13 = t34;

    // 0x180e4a803: mov rax, r13
    rax = v4189;

    // 0x180e4a806: shr rax, 0x3c
    rax = t35;

    // 0x180e4a80a: mov r8, r13
    r8 = v4189;

    // 0x180e4a810: shr r8, cl
    r8 = t36;

    // 0x180e4a813: mov ecx, eax
    rcx = t37;

    // 0x180e4a815: shr r8, cl
    r8 = t38;

    // 0x180e4a827: mov rax, qword ptr [rbp - 0xd8]
    rax = v3787;

    // 0x180e4a832: xor r8, r13
    r8 = t39;

    // 0x180e4a835: imul r8, rdx
    r8 = t40;

    // 0x180e4a839: xor r8, r9
    r8 = t41;

    // 0x180e4a848: xor rax, r8
    rax = t42;

    // 0x180e4a852: sete dil
    rdi = t43;

    // 0x180e4a856: and edi, esi
    rdi = t44;

    // 0x180e4a858: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2848;

    // 0x180e4a879: imul r12, rdi
    r12 = t45;

    // 0x180e4a87d: add rax, r12
    rax = t46;

    // 0x180e4a88e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3874;

    // 0x180e4a8a2: mov r10, qword ptr [rbp - 0x10]
    r10 = v3837;

    // 0x180e4a8aa: mov r9, qword ptr [rax + rdx]
    r9 = v3714;

    // 0x180e4a8b8: mov rdx, r9
    rdx = v4389;

    // 0x180e4a8c2: mov rax, rdx
    rax = v4402;

    // 0x180e4a8c9: mov r13, rdx
    r13 = v4402;

    // 0x180e4a8e4: mov r8, r9
    r8 = v4389;

    // 0x180e4a8ee: mov rax, r8
    rax = v4453;

    // 0x180e4a8f5: mov r12, r8
    r12 = v4453;

    // 0x180e4a91b: mov rsi, r9
    rsi = v4389;

    // 0x180e4a925: mov rax, rsi
    rax = v4519;

    // 0x180e4a92c: mov r8, rsi
    r8 = v4519;

    // 0x180e4a94e: mov rcx, rax
    rcx = v4558;

    // 0x180e4a990: mov rax, r9
    rax = v4641;

    // 0x180e4a997: mov r8, r9
    r8 = v4641;

    // 0x180e4a9cd: or eax, edi
    rax = t44;

    // 0x180e4a9cf: mov rcx, rax
    rcx = v4723;

    // 0x180e4a9e2: imul r15, rcx
    r15 = t47;

    // 0x180e4a9e6: mov rbx, rcx
    rbx = v4730;

    // 0x180e4a9ed: add rax, r15
    rax = t48;

    // 0x180e4a9fb: mov r8, qword ptr [rax + rcx]
    r8 = v3714;

    // 0x180e4aa16: mov r14, qword ptr [rbp - 0x30]
    r14 = v2850;

    // 0x180e4aa1d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3874;

    // 0x180e4aa3e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2831;

    // 0x180e4aa45: mov rsi, rdi
    rsi = v4833;

    // 0x180e4aa62: imul rax, qword ptr [rbp - 0x18]
    rax = v4864;

    // 0x180e4aa77: imul rdx, rbx
    rdx = t49;

    // 0x180e4aa7b: add rsi, rdx
    rsi = t50;

    // 0x180e4aa88: mov r12, r10
    r12 = v4383;

    // 0x180e4aa8b: add r9, rsi
    r9 = v4930;

    // 0x180e4aaa4: mov rdx, r8
    rdx = v4781;

    // 0x180e4aabc: mov rax, rdx
    rax = v5011;

    // 0x180e4aac6: mov rax, r8
    rax = v4781;

    // 0x180e4aaf1: mov rbx, rax
    rbx = v5091;

    // 0x180e4ab05: mov r15, qword ptr [rbp - 0x38]
    r15 = v2910;

    // 0x180e4ab09: mov rdi, r15
    rdi = v5113;

    // 0x180e4ab0c: xor rdi, rdx
    rdi = t51;

    // 0x180e4ab0f: imul rdi, rdx
    rdi = t52;

    // 0x180e4ab13: mov rsi, rdi
    rsi = v5124;

    // 0x180e4ab16: shr rsi, 0x3c
    rsi = t53;

    // 0x180e4ab1d: mov r13, r14
    r13 = v4795;

    // 0x180e4ab24: mov r8, rdi
    r8 = v5124;

    // 0x180e4ab2c: shr r8, cl
    r8 = t54;

    // 0x180e4ab2f: mov ecx, esi
    rcx = t55;

    // 0x180e4ab31: shr r8, cl
    r8 = t56;

    // 0x180e4ab34: xor r8, rdi
    r8 = t57;

    // 0x180e4ab37: imul r8, rdx
    r8 = t58;

    // 0x180e4ab3b: mov r11, r8
    r11 = v5186;

    // 0x180e4ab48: mov rdx, r15
    rdx = v5113;

    // 0x180e4ab4b: xor rdx, r8
    rdx = t59;

    // 0x180e4ab4e: imul rdx, r8
    rdx = t60;

    // 0x180e4ab52: mov rsi, rdx
    rsi = v5203;

    // 0x180e4ab55: shr rsi, 0x3c
    rsi = t61;

    // 0x180e4ab59: mov rdi, rdx
    rdi = v5203;

    // 0x180e4ab5e: shr rdi, cl
    rdi = t62;

    // 0x180e4ab61: mov ecx, esi
    rcx = t63;

    // 0x180e4ab63: shr rdi, cl
    rdi = t64;

    // 0x180e4ab66: xor rdi, rdx
    rdi = t65;

    // 0x180e4ab73: mov r10, r15
    r10 = v5113;

    // 0x180e4ab76: xor r10, rdx
    r10 = t66;

    // 0x180e4ab79: imul r10, rdx
    r10 = t67;

    // 0x180e4ab7d: mov rsi, r10
    rsi = v5255;

    // 0x180e4ab80: shr rsi, 0x3c
    rsi = t68;

    // 0x180e4ab84: mov r9, r10
    r9 = v5255;

    // 0x180e4ab89: shr r9, cl
    r9 = t69;

    // 0x180e4ab8c: mov ecx, esi
    rcx = t70;

    // 0x180e4ab8e: shr r9, cl
    r9 = t71;

    // 0x180e4ab91: imul rdi, r8
    rdi = t72;

    // 0x180e4ab95: xor r9, r10
    r9 = t73;

    // 0x180e4ab98: imul r9, rdx
    r9 = t74;

    // 0x180e4ab9c: xor r9, rdi
    r9 = t75;

    // 0x180e4aba9: mov r8, r15
    r8 = v5113;

    // 0x180e4abac: xor r8, rdx
    r8 = t76;

    // 0x180e4abaf: imul r8, rdx
    r8 = t77;

    // 0x180e4abb3: mov rsi, r8
    rsi = v5322;

    // 0x180e4abb6: shr rsi, 0x3c
    rsi = t78;

    // 0x180e4abba: mov r10, r8
    r10 = v5322;

    // 0x180e4abbf: shr r10, cl
    r10 = t79;

    // 0x180e4abc2: mov ecx, esi
    rcx = t80;

    // 0x180e4abc4: shr r10, cl
    r10 = t81;

    // 0x180e4abd1: xor rcx, r9
    rcx = t82;

    // 0x180e4abd4: xor r10, r8
    r10 = t83;

    // 0x180e4abd7: imul r10, rdx
    r10 = t84;

    // 0x180e4abdb: xor r10, rdi
    r10 = t85;

    // 0x180e4abe8: xor rdx, r10
    rdx = t86;

    // 0x180e4ac0b: add rax, qword ptr [rbp - 0xd8]
    rax = v3787;

    // 0x180e4ac19: xor r11, rdi
    r11 = t87;

    // 0x180e4ac2d: add rbx, r11
    rbx = t88;

    // 0x180e4ac33: or rdx, rcx
    rdx = t89;

    // 0x180e4ac36: sete r8b
    r8 = t90;

    // 0x180e4ac44: mov r9, r15
    r9 = v5113;

    // 0x180e4ac47: xor r9, rdx
    r9 = t91;

    // 0x180e4ac4a: imul r9, rdx
    r9 = t92;

    // 0x180e4ac4e: mov rsi, r9
    rsi = v5493;

    // 0x180e4ac51: shr rsi, 0x3c
    rsi = t93;

    // 0x180e4ac55: mov r10, r9
    r10 = v5493;

    // 0x180e4ac5b: shr r10, cl
    r10 = t94;

    // 0x180e4ac5e: mov ecx, esi
    rcx = t95;

    // 0x180e4ac60: shr r10, cl
    r10 = t96;

    // 0x180e4ac63: xor r10, r9
    r10 = t97;

    // 0x180e4ac66: imul r10, rdx
    r10 = t98;

    // 0x180e4ac6a: xor r10, rdi
    r10 = t99;

    // 0x180e4ac7f: sete cl
    rcx = t100;

    // 0x180e4ac82: and ecx, r8d
    rcx = t101;

    // 0x180e4ac85: mov rax, rcx
    rax = v5560;

    // 0x180e4ac96: mov rdx, r15
    rdx = v5113;

    // 0x180e4ac99: xor rdx, r8
    rdx = t102;

    // 0x180e4ac9c: imul rdx, r8
    rdx = t103;

    // 0x180e4aca0: mov rsi, rdx
    rsi = v5591;

    // 0x180e4aca3: shr rsi, 0x3c
    rsi = t104;

    // 0x180e4aca7: mov rdi, rdx
    rdi = v5591;

    // 0x180e4acad: shr rdi, cl
    rdi = t105;

    // 0x180e4acb0: mov ecx, esi
    rcx = t106;

    // 0x180e4acb2: shr rdi, cl
    rdi = t107;

    // 0x180e4acb5: xor rdi, rdx
    rdi = t108;

    // 0x180e4acc2: mov r9, r15
    r9 = v5113;

    // 0x180e4acc5: xor r9, rdx
    r9 = t109;

    // 0x180e4acc8: imul r9, rdx
    r9 = t110;

    // 0x180e4accc: mov rsi, r9
    rsi = v5643;

    // 0x180e4accf: shr rsi, 0x3c
    rsi = t111;

    // 0x180e4acd3: mov r10, r9
    r10 = v5643;

    // 0x180e4acd9: shr r10, cl
    r10 = t112;

    // 0x180e4acdc: mov ecx, esi
    rcx = t113;

    // 0x180e4acde: shr r10, cl
    r10 = t114;

    // 0x180e4ace1: imul rdi, r8
    rdi = t115;

    // 0x180e4ace5: xor r10, r9
    r10 = t116;

    // 0x180e4ace8: imul r10, rdx
    r10 = t117;

    // 0x180e4acec: imul rbx, rax
    rbx = t118;

    // 0x180e4acf0: xor r10, rdi
    r10 = t119;

    // 0x180e4acff: xor r9, r10
    r9 = t120;

    // 0x180e4ad02: setne al
    rax = t121;

    // 0x180e4ad16: mov r8, r15
    r8 = v5113;

    // 0x180e4ad19: xor r8, rdx
    r8 = t122;

    // 0x180e4ad1c: imul r8, rdx
    r8 = t123;

    // 0x180e4ad20: mov rsi, r8
    rsi = v5743;

    // 0x180e4ad23: shr rsi, 0x3c
    rsi = t124;

    // 0x180e4ad27: mov r10, r8
    r10 = v5743;

    // 0x180e4ad2d: shr r10, cl
    r10 = t125;

    // 0x180e4ad30: mov ecx, esi
    rcx = t126;

    // 0x180e4ad32: shr r10, cl
    r10 = t127;

    // 0x180e4ad35: xor r10, r8
    r10 = t128;

    // 0x180e4ad38: imul r10, rdx
    r10 = t129;

    // 0x180e4ad3c: xor r10, rdi
    r10 = t130;

    // 0x180e4ad49: xor rcx, r10
    rcx = t131;

    // 0x180e4ad56: or r9, rcx
    r9 = t132;

    // 0x180e4ad59: sete r8b
    r8 = t133;

    // 0x180e4ad67: mov r9, r15
    r9 = v5113;

    // 0x180e4ad6a: xor r9, rdx
    r9 = t134;

    // 0x180e4ad6d: imul r9, rdx
    r9 = t135;

    // 0x180e4ad71: mov rsi, r9
    rsi = v5842;

    // 0x180e4ad74: shr rsi, 0x3c
    rsi = t136;

    // 0x180e4ad78: mov r10, r9
    r10 = v5842;

    // 0x180e4ad82: shr r10, cl
    r10 = t137;

    // 0x180e4ad85: mov ecx, esi
    rcx = t138;

    // 0x180e4ad87: shr r10, cl
    r10 = t139;

    // 0x180e4ad8a: xor r10, r9
    r10 = t140;

    // 0x180e4ad8d: imul r10, rdx
    r10 = t141;

    // 0x180e4ad91: xor r10, rdi
    r10 = t142;

    // 0x180e4ada0: xor rdx, r10
    rdx = t143;

    // 0x180e4adaa: sete cl
    rcx = t144;

    // 0x180e4adad: mov r10, rcx
    r10 = v5925;

    // 0x180e4adba: mov r9, r15
    r9 = v5113;

    // 0x180e4adbd: xor r9, rdx
    r9 = t145;

    // 0x180e4adc0: imul r9, rdx
    r9 = t146;

    // 0x180e4adc4: mov rsi, r9
    rsi = v5940;

    // 0x180e4adc7: shr rsi, 0x3c
    rsi = t147;

    // 0x180e4adcb: mov rax, r9
    rax = v5940;

    // 0x180e4add1: shr rax, cl
    rax = t148;

    // 0x180e4add4: mov ecx, esi
    rcx = t149;

    // 0x180e4add6: shr rax, cl
    rax = t150;

    // 0x180e4add9: and r10d, r8d
    r10 = t151;

    // 0x180e4ade3: xor rax, r9
    rax = t152;

    // 0x180e4ade6: imul rax, rdx
    rax = t153;

    // 0x180e4adea: xor rax, rdi
    rax = t154;

    // 0x180e4adf4: mov rcx, rax
    rcx = v6004;

    // 0x180e4adf7: sub rcx, rbx
    rcx = t155;

    // 0x180e4ae04: add rdi, rcx
    rdi = t156;

    // 0x180e4ae07: imul rdi, r10
    rdi = t157;

    // 0x180e4ae0b: add rdi, rbx
    rdi = t158;

    // 0x180e4ae18: mov r8, qword ptr [rbp - 0x60]
    r8 = v3028;

    // 0x180e4ae1c: mov rdx, r8
    rdx = v6056;

    // 0x180e4ae1f: xor rdx, r15
    rdx = v6054;

    // 0x180e4ae26: mov rsi, rdx
    rsi = v6067;

    // 0x180e4ae36: mov r9, rdx
    r9 = v6067;

    // 0x180e4ae40: shr r9, cl
    r9 = v6101;

    // 0x180e4ae50: mov r10, r8
    r10 = v6056;

    // 0x180e4ae53: mov rax, r8
    rax = v6056;

    // 0x180e4ae56: xor r10, rdx
    r10 = v6124;

    // 0x180e4ae5d: mov rsi, r10
    rsi = v6137;

    // 0x180e4ae64: mov r8, r10
    r8 = v6137;

    // 0x180e4ae89: mov r10, rax
    r10 = v6128;

    // 0x180e4ae8c: mov r14, rax
    r14 = v6128;

    // 0x180e4ae8f: xor r10, rdx
    r10 = v6192;

    // 0x180e4ae96: mov rsi, r10
    rsi = v6205;

    // 0x180e4ae9d: mov r11, r10
    r11 = v6205;

    // 0x180e4aed1: mov r12, qword ptr [rbp - 0x18]
    r12 = v2878;

    // 0x180e4aee6: sub rsi, rdi
    rsi = t159;

    // 0x180e4aee9: imul rsi, rax
    rsi = v6298;

    // 0x180e4aeed: mov r15, rsi
    r15 = v6306;

    // 0x180e4af00: mov r10, r14
    r10 = v6196;

    // 0x180e4af03: xor r10, r9
    r10 = v6321;

    // 0x180e4af0a: mov rsi, r10
    rsi = v6332;

    // 0x180e4af11: mov r11, r10
    r11 = v6332;

    // 0x180e4af25: mov rsi, r12
    rsi = v6276;

    // 0x180e4af49: mov r10, rax
    r10 = v6408;

    // 0x180e4af5d: mov r9, r14
    r9 = v6196;

    // 0x180e4af60: xor r9, rdx
    r9 = v6428;

    // 0x180e4af67: mov rsi, r9
    rsi = v6439;

    // 0x180e4af6e: mov rax, r9
    rax = v6439;

    // 0x180e4af8c: mov rcx, rax
    rcx = v6483;

    // 0x180e4af8f: sub rcx, rdi
    rcx = t160;

    // 0x180e4af96: sub rcx, r15
    rcx = t161;

    // 0x180e4afa3: add r14, rcx
    r14 = t162;

    // 0x180e4afb0: lea rax, [r15 + r14]
    rax = v6310;

    // 0x180e4afb8: lea r9, [rax + rdi]
    r9 = t163;

    // 0x180e4afc6: sub r12, r9
    r12 = t164;

    // 0x180e4afd4: add r9, r12
    r9 = v6566;

    // 0x180e4afe1: mov r15, qword ptr [rbp - 0x48]
    r15 = v3002;

    // 0x180e4afe5: mov r10, r15
    r10 = v6605;

    // 0x180e4afe8: xor r10, rdx
    r10 = t165;

    // 0x180e4afeb: imul r10, rdx
    r10 = t166;

    // 0x180e4afef: mov rsi, r10
    rsi = v6616;

    // 0x180e4aff2: shr rsi, 0x3c
    rsi = t167;

    // 0x180e4aff6: mov r8, r10
    r8 = v6616;

    // 0x180e4b001: shr r8, cl
    r8 = t168;

    // 0x180e4b004: mov ecx, esi
    rcx = t169;

    // 0x180e4b006: shr r8, cl
    r8 = t170;

    // 0x180e4b013: sub r13, r9
    r13 = t171;

    // 0x180e4b016: xor r8, r10
    r8 = t172;

    // 0x180e4b019: imul r8, rdx
    r8 = t173;

    // 0x180e4b027: mov r9, r15
    r9 = v6605;

    // 0x180e4b02a: xor r9, rdx
    r9 = t174;

    // 0x180e4b02d: imul r9, rdx
    r9 = t175;

    // 0x180e4b031: mov rsi, r9
    rsi = v6684;

    // 0x180e4b034: shr rsi, 0x3c
    rsi = t176;

    // 0x180e4b038: mov r10, r9
    r10 = v6684;

    // 0x180e4b03d: shr r10, cl
    r10 = t177;

    // 0x180e4b040: mov ecx, esi
    rcx = t178;

    // 0x180e4b042: shr r10, cl
    r10 = t179;

    // 0x180e4b045: xor r10, r9
    r10 = t180;

    // 0x180e4b048: imul r10, rdx
    r10 = t181;

    // 0x180e4b04c: xor r10, r8
    r10 = t182;

    // 0x180e4b059: xor r9, r10
    r9 = t183;

    // 0x180e4b066: mov r10, r15
    r10 = v6605;

    // 0x180e4b069: xor r10, rdx
    r10 = t184;

    // 0x180e4b06c: imul r10, rdx
    r10 = t185;

    // 0x180e4b070: mov rsi, r10
    rsi = v6756;

    // 0x180e4b073: shr rsi, 0x3c
    rsi = t186;

    // 0x180e4b077: mov r11, r10
    r11 = v6756;

    // 0x180e4b07c: shr r11, cl
    r11 = t187;

    // 0x180e4b07f: mov ecx, esi
    rcx = t188;

    // 0x180e4b081: shr r11, cl
    r11 = t189;

    // 0x180e4b084: xor r11, r10
    r11 = t190;

    // 0x180e4b087: imul r11, rdx
    r11 = t191;

    // 0x180e4b08b: xor r11, r8
    r11 = t192;

    // 0x180e4b098: xor rcx, r11
    rcx = t193;

    // 0x180e4b09b: mov rax, qword ptr [rbp - 0x40]
    rax = v4730;

    // 0x180e4b09f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3837;

    // 0x180e4b0ad: or rcx, r9
    rcx = t194;

    // 0x180e4b0b0: sete r9b
    r9 = t195;

    // 0x180e4b0b4: and r9b, sil
    r9 = t196;

    // 0x180e4b0b7: mov rdx, r15
    rdx = v6605;

    // 0x180e4b0c4: xor rdx, r11
    rdx = t197;

    // 0x180e4b0c7: imul rdx, r11
    rdx = t198;

    // 0x180e4b0cb: mov rsi, rdx
    rsi = v6870;

    // 0x180e4b0ce: shr rsi, 0x3c
    rsi = t199;

    // 0x180e4b0d2: mov r10, rdx
    r10 = v6870;

    // 0x180e4b0d7: shr r10, cl
    r10 = t200;

    // 0x180e4b0da: mov ecx, esi
    rcx = t201;

    // 0x180e4b0dc: shr r10, cl
    r10 = t202;

    // 0x180e4b0df: xor r10, rdx
    r10 = t203;

    // 0x180e4b0e2: imul r10, r11
    r10 = t204;

    // 0x180e4b0e6: xor r10, r8
    r10 = t205;

    // 0x180e4b0f8: sete al
    rax = t206;

    // 0x180e4b105: xor r15, rdx
    r15 = t207;

    // 0x180e4b108: imul r15, rdx
    r15 = t208;

    // 0x180e4b10c: mov rsi, r15
    rsi = v6950;

    // 0x180e4b10f: shr rsi, 0x3c
    rsi = t209;

    // 0x180e4b113: mov r11, r15
    r11 = v6950;

    // 0x180e4b118: shr r11, cl
    r11 = t210;

    // 0x180e4b11b: mov ecx, esi
    rcx = t211;

    // 0x180e4b11d: shr r11, cl
    r11 = t212;

    // 0x180e4b124: mov rsi, rax
    rsi = v6939;

    // 0x180e4b129: xor r11, r15
    r11 = t213;

    // 0x180e4b12c: imul r11, rdx
    r11 = t214;

    // 0x180e4b130: xor r11, r8
    r11 = t215;

    // 0x180e4b13a: mov rcx, r11
    rcx = v7006;

    // 0x180e4b13d: sub rcx, rdi
    rcx = t216;

    // 0x180e4b140: sub rcx, qword ptr [rbp - 0x78]
    rcx = t217;

    // 0x180e4b144: sub rcx, r14
    rcx = v7034;

    // 0x180e4b147: sub rcx, r12
    rcx = v7042;

    // 0x180e4b14a: sub rcx, r13
    rcx = v7050;

    // 0x180e4b157: add rdx, rcx
    rdx = t218;

    // 0x180e4b15a: add rdi, qword ptr [rbp - 0x100]
    rdi = t219;

    // 0x180e4b161: add rdi, qword ptr [rbp - 0x80]
    rdi = t220;

    // 0x180e4b165: add rdi, r12
    rdi = v7084;

    // 0x180e4b168: add rdi, r13
    rdi = v7092;

    // 0x180e4b175: add rax, rdi
    rax = t221;

    // 0x180e4b17c: mov r9, rsi
    r9 = v6988;

    // 0x180e4b183: add rax, rdx
    rax = v7110;

    // 0x180e4b18a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2805;

    // 0x180e4b18e: mov rax, rdx
    rax = v7154;

    // 0x180e4b191: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2910;

    // 0x180e4b195: sub rax, rdi
    rax = t222;

    // 0x180e4b198: mov rsi, rax
    rsi = v7160;

    // 0x180e4b19d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5907;

    // 0x180e4b1a4: or rcx, qword ptr [rbp - 0x90]
    rcx = t223;

    // 0x180e4b1ab: setne al
    rax = t224;

    // 0x180e4b1ae: mov r8, rax
    r8 = v7186;

    // 0x180e4b1c2: imul rcx, rdx
    rcx = t225;

    // 0x180e4b1c6: mov rax, qword ptr [rbp - 0x108]
    rax = v5719;

    // 0x180e4b1cd: mov edx, eax
    rdx = t226;

    // 0x180e4b1cf: or dl, r8b
    rdx = t227;

    // 0x180e4b1d2: movzx edx, dl
    rdx = t228;

    // 0x180e4b1d5: mov rax, qword ptr [rbp - 0x20]
    rax = v5560;

    // 0x180e4b1d9: and edx, eax
    rdx = t229;

    // 0x180e4b1e2: or rdx, qword ptr [rbp - 0x58]
    rdx = t230;

    // 0x180e4b1e6: imul rdx, rsi
    rdx = t231;

    // 0x180e4b1ea: sub rcx, rdi
    rcx = t232;

    // 0x180e4b1ed: sub rcx, rdx
    rcx = t233;

    // 0x180e4b1f0: sub rsi, rdx
    rsi = t234;

    // 0x180e4b1f3: add rdx, rdi
    rdx = t235;

    // 0x180e4b1f6: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6408;

    // 0x180e4b201: add rdx, rcx
    rdx = v7279;

    // 0x180e4b204: sub rsi, rcx
    rsi = v7271;

    // 0x180e4b207: mov rcx, r9
    rcx = v7122;

    // 0x180e4b20a: mov r14, qword ptr [rbp - 0x18]
    r14 = v6578;

    // 0x180e4b20e: or rcx, r14
    rcx = v7311;

    // 0x180e4b211: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6821;

    // 0x180e4b215: or rcx, rbx
    rcx = v7320;

    // 0x180e4b21c: add rsi, rdx
    rsi = v7293;

    // 0x180e4b22d: mov r11, qword ptr [rbp - 0x30]
    r11 = v2850;

    // 0x180e4b25b: mov r12, qword ptr [rbp - 0x68]
    r12 = v3015;

    // 0x180e4b25f: xor rdx, r12
    rdx = t236;

    // 0x180e4b262: add rdx, rdi
    rdx = t237;

    // 0x180e4b26f: mov r8, qword ptr [rbp - 0x118]
    r8 = v2818;

    // 0x180e4b276: imul rsi, r8
    rsi = t238;

    // 0x180e4b27a: add rsi, rdi
    rsi = t239;

    // 0x180e4b27d: add rdi, r8
    rdi = t240;

    // 0x180e4b280: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5975;

    // 0x180e4b287: or r10, rax
    r10 = t241;

    // 0x180e4b297: mov rax, qword ptr [rbp - 0xe0]
    rax = v2943;

    // 0x180e4b29e: sub rax, r15
    rax = t242;

    // 0x180e4b2b2: add r8, rax
    r8 = t243;

    // 0x180e4b2b5: imul r8, r10
    r8 = t244;

    // 0x180e4b2b9: imul r10, rdi
    r10 = t245;

    // 0x180e4b2bd: sub rdx, r10
    rdx = t246;

    // 0x180e4b2c0: mov rax, qword ptr [rbp - 0x58]
    rax = v6278;

    // 0x180e4b2c4: imul rdx, rax
    rdx = v7490;

    // 0x180e4b2c8: sub rsi, r10
    rsi = t247;

    // 0x180e4b2cb: lea r9, [r10 + rdx]
    r9 = t248;

    // 0x180e4b2cf: sub rsi, rdx
    rsi = t249;

    // 0x180e4b2d2: sub rdi, r9
    rdi = t250;

    // 0x180e4b2d5: add rcx, r9
    rcx = t251;

    // 0x180e4b2d8: mov rdx, r13
    rdx = v7287;

    // 0x180e4b2db: or rdx, r14
    rdx = v7311;

    // 0x180e4b2e2: sub rsi, rdx
    rsi = v7514;

    // 0x180e4b2e5: sub rdi, rdx
    rdi = v7522;

    // 0x180e4b2e8: add rcx, rdx
    rcx = v7530;

    // 0x180e4b2eb: mov r10, rbx
    r10 = v7320;

    // 0x180e4b2f2: sub rdi, rsi
    rdi = v7559;

    // 0x180e4b2f5: add rcx, rsi
    rcx = v7567;

    // 0x180e4b302: add rdx, rcx
    rdx = t252;

    // 0x180e4b305: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6988;

    // 0x180e4b30d: add rdx, rdi
    rdx = v7599;

    // 0x180e4b32e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2989;

    // 0x180e4b332: mov r9, qword ptr [rbp - 0x38]
    r9 = v2910;

    // 0x180e4b336: sub rcx, r9
    rcx = t253;

    // 0x180e4b339: imul rcx, rax
    rcx = v7655;

    // 0x180e4b347: imul rsi, r9
    rsi = t254;

    // 0x180e4b34b: sub rsi, rcx
    rsi = t255;

    // 0x180e4b352: xor rdx, r12
    rdx = t256;

    // 0x180e4b355: lea r12, [rcx + r9]
    r12 = t257;

    // 0x180e4b359: add rcx, rsi
    rcx = v7663;

    // 0x180e4b35c: neg rcx
    rcx = t258;

    // 0x180e4b35f: mov rdi, rcx
    rdi = v7702;

    // 0x180e4b362: sub rdi, r9
    rdi = t259;

    // 0x180e4b365: add rdi, rdx
    rdi = t260;

    // 0x180e4b368: add rsi, r12
    rsi = v7692;

    // 0x180e4b36b: mov rdx, rdi
    rdx = v7720;

    // 0x180e4b372: sub rcx, rdx
    rcx = v7702;

    // 0x180e4b375: sub rdi, rdx
    rdi = v7720;

    // 0x180e4b378: add rsi, rdx
    rsi = v7728;

    // 0x180e4b37f: sub rdi, rcx
    rdi = v7750;

    // 0x180e4b382: add rsi, rcx
    rsi = v7758;

    // 0x180e4b385: mov r12, rbx
    r12 = v7607;

    // 0x180e4b38c: add rsi, rdi
    rsi = v7778;

    // 0x180e4b39d: mov rcx, rbx
    rcx = v7811;

    // 0x180e4b3a0: sub rcx, r8
    rcx = t261;

    // 0x180e4b3a3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2958;

    // 0x180e4b3aa: lea rdx, [rcx + rdi]
    rdx = t262;

    // 0x180e4b3ae: sub rdx, r15
    rdx = t263;

    // 0x180e4b3bb: imul rsi, qword ptr [rbp - 0xe0]
    rsi = t264;

    // 0x180e4b3c3: add rsi, rcx
    rsi = t265;

    // 0x180e4b3c6: sub rsi, r15
    rsi = t266;

    // 0x180e4b3c9: add r8, r15
    r8 = t267;

    // 0x180e4b3cc: imul rdx, rax
    rdx = v7827;

    // 0x180e4b3d0: sub rsi, rdx
    rsi = t268;

    // 0x180e4b3d7: add r8, rdx
    r8 = t269;

    // 0x180e4b3da: add r8, rsi
    r8 = v7881;

    // 0x180e4b3dd: mov rax, qword ptr [rbp - 0x98]
    rax = v5091;

    // 0x180e4b3e4: sub rax, r8
    rax = t270;

    // 0x180e4b3e7: add rax, rbx
    rax = t271;

    // 0x180e4b3ea: add rcx, qword ptr [rbp - 0x130]
    rcx = t272;

    // 0x180e4b3f1: sub rcx, rdx
    rcx = t273;

    // 0x180e4b3f4: sub rcx, rsi
    rcx = v7923;

    // 0x180e4b3f7: mov rdx, rax
    rdx = v7907;

    // 0x180e4b3fe: sub rcx, rdx
    rcx = v7931;

    // 0x180e4b401: sub rax, rdx
    rax = v7907;

    // 0x180e4b404: add rdx, r8
    rdx = v7889;

    // 0x180e4b40b: sub rax, rcx
    rax = v7953;

    // 0x180e4b40e: add rdx, rcx
    rdx = v7961;

    // 0x180e4b41b: add rcx, rdx
    rcx = t274;

    // 0x180e4b41e: mov r10, r12
    r10 = v7786;

    // 0x180e4b425: add rcx, rax
    rcx = v7991;

    // 0x180e4b43c: sub rax, rdi
    rax = t275;

    // 0x180e4b43f: mov r8, rdi
    r8 = v7823;

    // 0x180e4b44c: add rcx, rax
    rcx = t276;

    // 0x180e4b44f: mov rax, qword ptr [rbp - 0x138]
    rax = v4694;

    // 0x180e4b467: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4284;

    // 0x180e4b46e: or rdx, qword ptr [rbp - 0xa8]
    rdx = t277;

    // 0x180e4b475: or rdx, qword ptr [rbp - 0xb0]
    rdx = t278;

    // 0x180e4b47c: setne dl
    rdx = t279;

    // 0x180e4b47f: and dl, al
    rdx = t280;

    // 0x180e4b481: or dl, byte ptr [rbp - 0x24]
    rdx = t281;

    // 0x180e4b484: movzx eax, dl
    rax = t282;

    // 0x180e4b491: mov r10, rax
    r10 = v8121;

    // 0x180e4b49e: mov rdi, r9
    rdi = v7653;

    // 0x180e4b4a1: xor rdi, rax
    rdi = t283;

    // 0x180e4b4a4: imul rdi, rax
    rdi = t284;

    // 0x180e4b4a8: mov rdx, rdi
    rdx = v8138;

    // 0x180e4b4ab: shr rdx, 0x3c
    rdx = t285;

    // 0x180e4b4af: mov rsi, rdi
    rsi = v8138;

    // 0x180e4b4b7: shr rsi, cl
    rsi = t286;

    // 0x180e4b4ba: mov ecx, edx
    rcx = t287;

    // 0x180e4b4bc: shr rsi, cl
    rsi = t288;

    // 0x180e4b4bf: add r10, r8
    r10 = v8041;

    // 0x180e4b4c6: xor rsi, rdi
    rsi = t289;

    // 0x180e4b4d3: mov rcx, r9
    rcx = v7653;

    // 0x180e4b4d6: xor rcx, rdi
    rcx = t290;

    // 0x180e4b4d9: imul rcx, rdi
    rcx = t291;

    // 0x180e4b4dd: mov rdx, rcx
    rdx = v8211;

    // 0x180e4b4e0: shr rdx, 0x3c
    rdx = t292;

    // 0x180e4b4e4: mov r13, rcx
    r13 = v8211;

    // 0x180e4b4e7: mov r8, rcx
    r8 = v8211;

    // 0x180e4b4ec: shr r13, cl
    r13 = t293;

    // 0x180e4b4ef: mov ecx, edx
    rcx = t294;

    // 0x180e4b4f1: shr r13, cl
    r13 = t295;

    // 0x180e4b4f4: imul rsi, rax
    rsi = t296;

    // 0x180e4b4f8: xor r13, r8
    r13 = t297;

    // 0x180e4b4fb: imul r13, rdi
    r13 = t298;

    // 0x180e4b4ff: xor r13, rsi
    r13 = t299;

    // 0x180e4b50c: xor rax, r13
    rax = t300;

    // 0x180e4b519: add r9, rax
    r9 = t301;

    // 0x180e4b521: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2848;

    // 0x180e4b535: lea ecx, [r9 + r12]
    rcx = t302;

    // 0x180e4b539: and ecx, esi
    rcx = t303;

    // 0x180e4b53b: mov r11, r12
    r11 = v8290;

    // 0x180e4b54c: mov rax, r9
    rax = v8280;

    // 0x180e4b54f: shr rax, 0x15
    rax = t304;

    // 0x180e4b557: seta bl
    rbx = t305;

    // 0x180e4b55a: add eax, ebx
    rax = t306;

    // 0x180e4b55c: lea esi, [rax + r11]
    rsi = t307;

    // 0x180e4b560: mov r8d, esi
    r8 = t307;

    // 0x180e4b563: shl rsi, 0x15
    rsi = t308;

    // 0x180e4b567: or rcx, rsi
    rcx = t309;

    // 0x180e4b56f: and r8d, esi
    r8 = t310;

    // 0x180e4b572: mov r14, r12
    r14 = v8290;

    // 0x180e4b586: mov rdx, r9
    rdx = v8280;

    // 0x180e4b589: shr rdx, 0x2a
    rdx = t311;

    // 0x180e4b592: seta sil
    rsi = t312;

    // 0x180e4b59e: sete r8b
    r8 = t313;

    // 0x180e4b5a2: mov eax, r8d
    rax = t314;

    // 0x180e4b5a5: and eax, ebx
    rax = t315;

    // 0x180e4b5a7: or eax, esi
    rax = t316;

    // 0x180e4b5a9: add eax, edx
    rax = t317;

    // 0x180e4b5ab: lea edx, [rax + r14]
    rdx = t318;

    // 0x180e4b5af: mov edi, edx
    rdi = t318;

    // 0x180e4b5b1: shl rdx, 0x2a
    rdx = t319;

    // 0x180e4b5bf: and rcx, r10
    rcx = t320;

    // 0x180e4b5c2: or rcx, rdx
    rcx = t321;

    // 0x180e4b5ca: and edi, edx
    rdi = t322;

    // 0x180e4b5cc: mov rdx, r12
    rdx = v8290;

    // 0x180e4b5da: shr r9, 0x3f
    r9 = t323;

    // 0x180e4b5de: xor r9d, edx
    r9 = t324;

    // 0x180e4b5e4: seta dl
    rdx = t325;

    // 0x180e4b5e7: and r8b, bl
    r8 = t326;

    // 0x180e4b5ea: or sil, r8b
    rsi = t327;

    // 0x180e4b5f2: sete al
    rax = t328;

    // 0x180e4b5f5: and al, sil
    rax = t329;

    // 0x180e4b5f8: or al, dl
    rax = t330;

    // 0x180e4b5fa: xor al, r9b
    rax = t331;

    // 0x180e4b5fd: movzx eax, al
    rax = t332;

    // 0x180e4b600: shl rax, 0x3f
    rax = t333;

    // 0x180e4b604: btr rcx, 0x3f
    rcx = t334;

    // 0x180e4b609: or rcx, rax
    rcx = t335;

    // 0x180e4b60c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6278;

    // 0x180e4b610: or rbx, qword ptr [rbp - 0x18]
    rbx = v8655;

    // 0x180e4b614: mov rax, rbx
    rax = v8657;

    // 0x180e4b617: or rax, qword ptr [rbp - 0x108]
    rax = t336;

    // 0x180e4b61e: or rax, qword ptr [rbp - 0x88]
    rax = t337;

    // 0x180e4b62f: imul rsi, rcx
    rsi = t338;

    // 0x180e4b63d: imul rdx, rcx
    rdx = t339;

    // 0x180e4b641: mov r9, qword ptr [rbp - 0x10]
    r9 = v6988;

    // 0x180e4b645: or rax, r9
    rax = v8673;

    // 0x180e4b648: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6408;

    // 0x180e4b64f: or rax, rdi
    rax = v8694;

    // 0x180e4b652: mov r8, qword ptr [rbp - 0x40]
    r8 = v6821;

    // 0x180e4b656: or rax, r8
    rax = v8703;

    // 0x180e4b659: add rdx, r12
    rdx = t340;

    // 0x180e4b65c: imul rdx, rax
    rdx = t341;

    // 0x180e4b660: add rdx, rsi
    rdx = t342;

    // 0x180e4b663: mov rax, qword ptr [rbp - 0x70]
    rax = v2989;

    // 0x180e4b667: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2943;

    // 0x180e4b66e: sub rax, rcx
    rax = t343;

    // 0x180e4b671: or rbx, r9
    rbx = v8657;

    // 0x180e4b674: or rbx, rdi
    rbx = v8751;

    // 0x180e4b677: or rbx, r8
    rbx = v8758;

    // 0x180e4b67e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7226;

    // 0x180e4b685: or rsi, rbx
    rsi = t344;

    // 0x180e4b688: imul rax, rsi
    rax = t345;

    // 0x180e4b68c: add rax, rcx
    rax = t346;

    // 0x180e4b693: mov rax, qword ptr [rbp - 0x68]
    rax = v3015;

    // 0x180e4b697: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2818;

    // 0x180e4b69e: sub rax, rcx
    rax = t347;

    // 0x180e4b6a1: imul rax, rsi
    rax = t348;

    // 0x180e4b6a5: add rax, rcx
    rax = t349;

    // 0x180e4b6b6: xor rcx, r13
    rcx = t350;

    // 0x180e4b6c3: add rax, rcx
    rax = t351;

    // 0x180e4b6c6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3028;

    // 0x180e4b6ca: add rcx, qword ptr [rbp - 0x110]
    rcx = v5394;

    // 0x180e4b6d5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5560;

    // 0x180e4b6d9: imul rsi, rcx
    rsi = t352;

    // 0x180e4b6dd: lea r13d, [rax + r12]
    r13 = t353;

    // 0x180e4b6e7: and r13d, r8d
    r13 = t354;

    // 0x180e4b6ea: mov rdi, rax
    rdi = v8861;

    // 0x180e4b6ed: shr rdi, 0x15
    rdi = t355;

    // 0x180e4b6fa: seta cl
    rcx = t356;

    // 0x180e4b6fd: add edi, ecx
    rdi = t357;

    // 0x180e4b6ff: add r11d, edi
    r11 = t358;

    // 0x180e4b702: mov ebx, r11d
    rbx = t358;

    // 0x180e4b705: shl r11, 0x15
    r11 = t359;

    // 0x180e4b709: or r13, r11
    r13 = t360;

    // 0x180e4b70c: and ebx, r8d
    rbx = t361;

    // 0x180e4b715: mov r9, rax
    r9 = v8861;

    // 0x180e4b718: shr r9, 0x2a
    r9 = t362;

    // 0x180e4b722: seta r10b
    r10 = t363;

    // 0x180e4b730: mov r8, qword ptr [rbp - 0x170]
    r8 = v4944;

    // 0x180e4b737: mov r15, qword ptr [rbp - 0x160]
    r15 = v5419;

    // 0x180e4b74b: sete r15b
    r15 = t364;

    // 0x180e4b74f: mov r12d, r15d
    r12 = t365;

    // 0x180e4b752: and r12d, ecx
    r12 = t366;

    // 0x180e4b755: or r12d, r10d
    r12 = t367;

    // 0x180e4b758: add r12d, r9d
    r12 = t368;

    // 0x180e4b765: and r13, rdi
    r13 = t369;

    // 0x180e4b768: add r14d, r12d
    r14 = t370;

    // 0x180e4b76b: and r11d, r14d
    r11 = t371;

    // 0x180e4b76e: shl r14, 0x2a
    r14 = t372;

    // 0x180e4b772: or r13, r14
    r13 = t373;

    // 0x180e4b775: shr rax, 0x3f
    rax = t374;

    // 0x180e4b779: xor eax, dword ptr [rbp - 0xa8]
    rax = t375;

    // 0x180e4b786: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2673;

    // 0x180e4b78d: mov r8, qword ptr [rbp - 0x48]
    r8 = v7135;

    // 0x180e4b794: mov r8, qword ptr [rbp - 0x50]
    r8 = v7333;

    // 0x180e4b79c: mov r8, qword ptr [rbp - 0x80]
    r8 = v7613;

    // 0x180e4b7a4: mov r8, qword ptr [rbp - 0x78]
    r8 = v7792;

    // 0x180e4b7ac: mov r8, qword ptr [rbp - 0x98]
    r8 = v8005;

    // 0x180e4b7ba: mov r8, qword ptr [rbp - 0x30]
    r8 = v8174;

    // 0x180e4b7cc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8796;

    // 0x180e4b7d7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8831;

    // 0x180e4b7e2: seta dl
    rdx = t376;

    // 0x180e4b7e5: and r15b, cl
    r15 = t377;

    // 0x180e4b7e8: or r10b, r15b
    r10 = t378;

    // 0x180e4b7f2: sete cl
    rcx = t379;

    // 0x180e4b7f5: and cl, r10b
    rcx = t380;

    // 0x180e4b7f8: or cl, dl
    rcx = t381;

    // 0x180e4b7fa: xor cl, al
    rcx = t382;

    // 0x180e4b7fc: movzx eax, cl
    rax = t383;

    // 0x180e4b7ff: shl rax, 0x3f
    rax = t384;

    // 0x180e4b803: btr r13, 0x3f
    r13 = t385;

    // 0x180e4b808: or r13, rax
    r13 = t386;

    // 0x180e4b815: imul rax, r13
    rax = t387;

    // 0x180e4b819: mov r13, qword ptr [rbp - 0x110]
    r13 = v5394;

    // 0x180e4b820: sub r13, rsi
    r13 = t388;

    // 0x180e4b823: add r13, rax
    r13 = t389;

    // 0x180e4b830: add rax, qword ptr [rbp - 0x150]
    rax = t390;

    // 0x180e4b837: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4837;

    // 0x180e4b83e: sub rcx, qword ptr [rbp - 0x120]
    rcx = t391;

    // 0x180e4b845: add rax, rcx
    rax = t392;

    // 0x180e4b848: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5975;

    // 0x180e4b84f: imul rax, rdx
    rax = t393;

    // 0x180e4b853: sub rcx, rax
    rcx = t394;

    // 0x180e4b85d: sub rcx, qword ptr [rbp - 0x100]
    rcx = t395;

    // 0x180e4b86e: add r11, rcx
    r11 = t396;

    // 0x180e4b871: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6408;

    // 0x180e4b886: imul rdi, qword ptr [rbp - 0x20]
    rdi = t397;

    // 0x180e4b895: add r15, rdi
    r15 = t398;

    // 0x180e4b898: imul r15, rdx
    r15 = t399;

    // 0x180e4b89c: sub rdi, r15
    rdi = t400;

    // 0x180e4b8a9: add r9, rdi
    r9 = t401;

    // 0x180e4b8ac: mov r8, qword ptr [rbp - 0x58]
    r8 = v6278;

    // 0x180e4b8b0: imul r9, r8
    r9 = v9444;

    // 0x180e4b8b4: sub rdi, r9
    rdi = t402;

    // 0x180e4b8c1: add r10, rdi
    r10 = t403;

    // 0x180e4b8c8: or rcx, r8
    rcx = v9452;

    // 0x180e4b8cb: imul r13, rdx
    r13 = t404;

    // 0x180e4b8cf: mov r14, qword ptr [rbp - 0x60]
    r14 = v8871;

    // 0x180e4b8d3: sub r14, rsi
    r14 = t405;

    // 0x180e4b8d6: sub r14, r13
    r14 = t406;

    // 0x180e4b8d9: mov r12, qword ptr [rbp - 0x178]
    r12 = v4781;

    // 0x180e4b8e7: imul rcx, r14
    rcx = v9501;

    // 0x180e4b8eb: sub r12, rsi
    r12 = t407;

    // 0x180e4b8ee: sub r12, rcx
    r12 = t408;

    // 0x180e4b8f1: sub r12, r13
    r12 = t409;

    // 0x180e4b8fe: add r12, rbx
    r12 = t410;

    // 0x180e4b901: add rsi, qword ptr [rbp - 0xd8]
    rsi = t411;

    // 0x180e4b908: add rsi, r13
    rsi = t412;

    // 0x180e4b90b: sub r14, rcx
    r14 = t413;

    // 0x180e4b90e: add rsi, rcx
    rsi = t414;

    // 0x180e4b911: mov rcx, r12
    rcx = v9549;

    // 0x180e4b919: sub r14, rcx
    r14 = v9573;

    // 0x180e4b91c: sub r12, rcx
    r12 = v9549;

    // 0x180e4b91f: add rsi, rcx
    rsi = v9581;

    // 0x180e4b922: mov r8, qword ptr [rbp - 0x40]
    r8 = v6821;

    // 0x180e4b92a: sub r12, r14
    r12 = v9603;

    // 0x180e4b92d: add rsi, r14
    rsi = v9611;

    // 0x180e4b930: mov r13, qword ptr [rbp - 0x10]
    r13 = v6988;

    // 0x180e4b938: add rsi, r12
    rsi = v9633;

    // 0x180e4b93b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2673;

    // 0x180e4b949: mov r14, qword ptr [rbp - 0x188]
    r14 = v2974;

    // 0x180e4b950: mov r12, qword ptr [rbp - 0x180]
    r12 = v3041;

    // 0x180e4b957: sub r12, r14
    r12 = t415;

    // 0x180e4b964: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5560;

    // 0x180e4b968: imul rcx, rsi
    rcx = t416;

    // 0x180e4b96c: imul rsi, r12
    rsi = t417;

    // 0x180e4b97a: imul rbx, r14
    rbx = t418;

    // 0x180e4b97e: sub rbx, rsi
    rbx = t419;

    // 0x180e4b981: imul rbx, qword ptr [rbp - 0xd0]
    rbx = t420;

    // 0x180e4b989: add r14, rsi
    r14 = t421;

    // 0x180e4b98c: sub r12, rsi
    r12 = t422;

    // 0x180e4b98f: add r14, rbx
    r14 = t423;

    // 0x180e4b992: sub r12, rbx
    r12 = t424;

    // 0x180e4b995: imul r12, qword ptr [rbp - 0x38]
    r12 = v9734;

    // 0x180e4b99a: add r12, r14
    r12 = t425;

    // 0x180e4b9a4: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9371;

    // 0x180e4b9ab: sub rdx, r11
    rdx = v9765;

    // 0x180e4b9b8: add rsi, rdx
    rsi = t426;

    // 0x180e4b9bb: add rax, qword ptr [rbp - 0x120]
    rax = t427;

    // 0x180e4b9c2: mov r12, r8
    r12 = v9619;

    // 0x180e4b9c9: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7006;

    // 0x180e4b9d0: sub r8, rax
    r8 = t428;

    // 0x180e4b9d3: sub r8, r11
    r8 = v9801;

    // 0x180e4b9d6: sub r8, rsi
    r8 = v9809;

    // 0x180e4b9d9: mov rbx, r8
    rbx = v9817;

    // 0x180e4b9e6: add r8, rbx
    r8 = t429;

    // 0x180e4b9e9: mov r14, qword ptr [rbp - 0x100]
    r14 = v2792;

    // 0x180e4b9f0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2831;

    // 0x180e4b9f7: add rax, r14
    rax = t430;

    // 0x180e4b9fa: add rax, rdx
    rax = t431;

    // 0x180e4b9fd: add rax, r11
    rax = v9849;

    // 0x180e4ba00: add rax, rsi
    rax = v9857;

    // 0x180e4ba0d: add rdx, rax
    rdx = t432;

    // 0x180e4ba14: add rdx, r8
    rdx = v9875;

    // 0x180e4ba17: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2673;

    // 0x180e4ba51: sub rdi, r10
    rdi = v9458;

    // 0x180e4ba5e: add rax, rdi
    rax = t433;

    // 0x180e4ba66: sub rdi, rax
    rdi = v9950;

    // 0x180e4ba73: add rdx, rdi
    rdx = t434;

    // 0x180e4ba7a: sub rdi, rdx
    rdi = v9972;

    // 0x180e4ba87: add rsi, rdi
    rsi = t435;

    // 0x180e4ba8e: add rcx, qword ptr [rbp - 0xf0]
    rcx = t436;

    // 0x180e4ba95: add rcx, r15
    rcx = t437;

    // 0x180e4ba98: add rcx, r9
    rcx = t438;

    // 0x180e4ba9b: add rcx, r10
    rcx = v10032;

    // 0x180e4ba9e: add rcx, rax
    rcx = v10040;

    // 0x180e4baa1: add rcx, rdx
    rcx = v10048;

    // 0x180e4baa4: add rcx, rsi
    rcx = v10056;

    // 0x180e4baa7: add rcx, qword ptr [rbp - 0x48]
    rcx = t439;

    // 0x180e4bab5: add rax, rcx
    rax = t440;

    // 0x180e4bab8: mov r12, r8
    r12 = v9895;

    // 0x180e4bac2: pop rbp
    rbp = v2057;

    // 0x1803a0fd2: mov rsp, r12
    rsp = v10090;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9144;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9157;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9170;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9183;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9196;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9220;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9233;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9647;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9746;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1800f371f: mov rax, rcx
    rax = v10132;

    // 0x1800f372c: mov r11, r8
    r11 = v10124;

    // 0x1800f372f: imul r11, r10
    r11 = t441;

    // 0x1800f3733: mov rsi, r11
    rsi = v10214;

    // 0x1800f3736: shr rsi, 0x20
    rsi = t442;

    // 0x1800f373a: mov rcx, r11
    rcx = v10214;

    // 0x1800f373d: shr rcx, 0x3c
    rcx = t443;

    // 0x1800f3741: shr rsi, cl
    rsi = t444;

    // 0x1800f3744: mov r9, rdx
    r9 = v10134;

    // 0x1800f3747: xor rsi, r11
    rsi = t445;

    // 0x1800f374a: imul rsi, r10
    rsi = t446;

    // 0x1800f374e: xor rsi, r8
    rsi = t447;

    // 0x1800f375b: imul rcx, rsi
    rcx = t448;

    // 0x1800f3769: xor rdx, r8
    rdx = t449;

    // 0x1800f376c: xor rdx, rcx
    rdx = t450;

    // 0x1800f3779: imul rcx, rsi
    rcx = t451;

    // 0x1800f3784: sub r10, rcx
    r10 = t452;

    // 0x1800f3787: mov rcx, rax
    rcx = v10208;

    // 0x1800f378a: mov r8, r9
    r8 = v10243;

    // 0x1800f378d: pop rsi
    rsi = v10160;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t453;
    *(uint8_t*)0x7fff001fee4e = t454;
    *(uint8_t*)0x7fff001fee4d = t455;
    *(uint8_t*)0x7fff001fee4c = t456;
    *(uint8_t*)0x7fff001fee4b = t457;
    *(uint8_t*)0x7fff001fee4a = t458;
    *(uint8_t*)0x7fff001fee49 = t459;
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
    *(uint8_t*)0x7fff001fee7f = t460;
    *(uint8_t*)0x7fff001fee7e = t461;
    *(uint8_t*)0x7fff001fee7d = t462;
    *(uint8_t*)0x7fff001fee7c = t463;
    *(uint8_t*)0x7fff001fee7b = t464;
    *(uint8_t*)0x7fff001fee7a = t465;
    *(uint8_t*)0x7fff001fee79 = t466;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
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
    *(uint8_t*)0x7fff001feebf = t474;
    *(uint8_t*)0x7fff001feebe = t475;
    *(uint8_t*)0x7fff001feebd = t476;
    *(uint8_t*)0x7fff001feebc = t477;
    *(uint8_t*)0x7fff001feebb = t478;
    *(uint8_t*)0x7fff001feeba = t479;
    *(uint8_t*)0x7fff001feeb9 = t480;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t481;
    *(uint8_t*)0x7fff001feec6 = t482;
    *(uint8_t*)0x7fff001feec5 = t483;
    *(uint8_t*)0x7fff001feec4 = t484;
    *(uint8_t*)0x7fff001feec3 = t485;
    *(uint8_t*)0x7fff001feec2 = t486;
    *(uint8_t*)0x7fff001feec1 = t487;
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
    *(uint8_t*)0x7fff001feee7 = t488;
    *(uint8_t*)0x7fff001feee6 = t489;
    *(uint8_t*)0x7fff001feee5 = t490;
    *(uint8_t*)0x7fff001feee4 = t491;
    *(uint8_t*)0x7fff001feee3 = t492;
    *(uint8_t*)0x7fff001feee2 = t493;
    *(uint8_t*)0x7fff001feee1 = t494;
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
    *(uint8_t*)0x7fff001feeff = t495;
    *(uint8_t*)0x7fff001feefe = t496;
    *(uint8_t*)0x7fff001feefd = t497;
    *(uint8_t*)0x7fff001feefc = t498;
    *(uint8_t*)0x7fff001feefb = t499;
    *(uint8_t*)0x7fff001feefa = t500;
    *(uint8_t*)0x7fff001feef9 = t501;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t502;
    *(uint8_t*)0x7fff001fef0e = t503;
    *(uint8_t*)0x7fff001fef0d = t504;
    *(uint8_t*)0x7fff001fef0c = t505;
    *(uint8_t*)0x7fff001fef0b = t506;
    *(uint8_t*)0x7fff001fef0a = t507;
    *(uint8_t*)0x7fff001fef09 = t508;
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
    *(uint8_t*)0x7fff001fef37 = t509;
    *(uint8_t*)0x7fff001fef36 = t510;
    *(uint8_t*)0x7fff001fef35 = t511;
    *(uint8_t*)0x7fff001fef34 = t512;
    *(uint8_t*)0x7fff001fef33 = t513;
    *(uint8_t*)0x7fff001fef32 = t514;
    *(uint8_t*)0x7fff001fef31 = t515;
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
    *(uint8_t*)0x7fff001fef67 = t516;
    *(uint8_t*)0x7fff001fef66 = t517;
    *(uint8_t*)0x7fff001fef65 = t518;
    *(uint8_t*)0x7fff001fef64 = t519;
    *(uint8_t*)0x7fff001fef63 = t520;
    *(uint8_t*)0x7fff001fef62 = t521;
    *(uint8_t*)0x7fff001fef61 = t522;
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
    *(uint8_t*)0x7fff001fef7f = t523;
    *(uint8_t*)0x7fff001fef7e = t524;
    *(uint8_t*)0x7fff001fef7d = t525;
    *(uint8_t*)0x7fff001fef7c = t526;
    *(uint8_t*)0x7fff001fef7b = t527;
    *(uint8_t*)0x7fff001fef7a = t528;
    *(uint8_t*)0x7fff001fef79 = t529;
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
    *(uint8_t*)0x7fff001fefbf = t530;
    *(uint8_t*)0x7fff001fefbe = t531;
    *(uint8_t*)0x7fff001fefbd = t532;
    *(uint8_t*)0x7fff001fefbc = t533;
    *(uint8_t*)0x7fff001fefbb = t534;
    *(uint8_t*)0x7fff001fefba = t535;
    *(uint8_t*)0x7fff001fefb9 = t536;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ef260: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800ab9e1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800ab9f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e4a2f8: push rbp
    *(uint8_t*)0x7fff001fee37 = t530;
    *(uint8_t*)0x7fff001fee36 = t531;
    *(uint8_t*)0x7fff001fee35 = t532;
    *(uint8_t*)0x7fff001fee34 = t533;
    *(uint8_t*)0x7fff001fee33 = t534;
    *(uint8_t*)0x7fff001fee32 = t535;
    *(uint8_t*)0x7fff001fee31 = t536;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e4a307: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x78;
    *(uint8_t*)0x7fff001fed36 = 0x25;
    *(uint8_t*)0x7fff001fed35 = 0xf0;
    *(uint8_t*)0x7fff001fed34 = 0xc2;
    *(uint8_t*)0x7fff001fed33 = 0xf5;
    *(uint8_t*)0x7fff001fed32 = 0x44;
    *(uint8_t*)0x7fff001fed31 = 0xde;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x180e4a313: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t537;
    *(uint8_t*)0x7fff001fede6 = t538;
    *(uint8_t*)0x7fff001fede5 = t539;
    *(uint8_t*)0x7fff001fede4 = t540;
    *(uint8_t*)0x7fff001fede3 = t541;
    *(uint8_t*)0x7fff001fede2 = t542;
    *(uint8_t*)0x7fff001fede1 = t543;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x180e4a31c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t544;
    *(uint8_t*)0x7fff001fed1e = t545;
    *(uint8_t*)0x7fff001fed1d = t546;
    *(uint8_t*)0x7fff001fed1c = t547;
    *(uint8_t*)0x7fff001fed1b = t548;
    *(uint8_t*)0x7fff001fed1a = t549;
    *(uint8_t*)0x7fff001fed19 = t550;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x180e4a328: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x180e4a365: cmp r13, rax
    *(bytes<0>*)<sym> = 0x17d193afb354061c;

    // 0x180e4a38e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t551;
    *(uint8_t*)0x7fff001fedfe = t552;
    *(uint8_t*)0x7fff001fedfd = t553;
    *(uint8_t*)0x7fff001fedfc = t554;
    *(uint8_t*)0x7fff001fedfb = t555;
    *(uint8_t*)0x7fff001fedfa = t556;
    *(uint8_t*)0x7fff001fedf9 = t557;
    *(uint64_t*)0x7fff001fedf8 = v2910;

    // 0x180e4a3a4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t558;
    *(uint8_t*)0x7fff001fed56 = t559;
    *(uint8_t*)0x7fff001fed55 = t560;
    *(uint8_t*)0x7fff001fed54 = t561;
    *(uint8_t*)0x7fff001fed53 = t562;
    *(uint8_t*)0x7fff001fed52 = t563;
    *(uint8_t*)0x7fff001fed51 = t564;
    *(uint64_t*)0x7fff001fed50 = v2943;

    // 0x180e4a3bc: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t565;
    *(uint8_t*)0x7fff001fed7e = t566;
    *(uint8_t*)0x7fff001fed7d = t567;
    *(uint8_t*)0x7fff001fed7c = t568;
    *(uint8_t*)0x7fff001fed7b = t569;
    *(uint8_t*)0x7fff001fed7a = t570;
    *(uint8_t*)0x7fff001fed79 = t571;
    *(uint64_t*)0x7fff001fed78 = v2958;

    // 0x180e4a3cb: mov eax, dword ptr [r12 + 0xc8]
    *(bytes<0>*)<sym> = t572;

    // 0x180e4a3d3: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t573;
    *(uint8_t*)0x7fff001fecae = t574;
    *(uint8_t*)0x7fff001fecad = t575;
    *(uint8_t*)0x7fff001fecac = t576;
    *(uint8_t*)0x7fff001fecab = t506;
    *(uint8_t*)0x7fff001fecaa = t507;
    *(uint8_t*)0x7fff001feca9 = t508;
    *(uint64_t*)0x7fff001feca8 = v2974;

    // 0x180e4a3ea: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2989;

    // 0x180e4a3f6: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t577;
    *(uint8_t*)0x7fff001fedee = t578;
    *(uint8_t*)0x7fff001feded = t579;
    *(uint8_t*)0x7fff001fedec = t580;
    *(uint8_t*)0x7fff001fedeb = t581;
    *(uint8_t*)0x7fff001fedea = t582;
    *(uint8_t*)0x7fff001fede9 = t583;
    *(uint64_t*)0x7fff001fede8 = v3002;

    // 0x180e4a402: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t584;
    *(uint8_t*)0x7fff001fedce = t585;
    *(uint8_t*)0x7fff001fedcd = t586;
    *(uint8_t*)0x7fff001fedcc = t587;
    *(uint8_t*)0x7fff001fedcb = t588;
    *(uint8_t*)0x7fff001fedca = t589;
    *(uint8_t*)0x7fff001fedc9 = t590;
    *(uint64_t*)0x7fff001fedc8 = v3015;

    // 0x180e4a40e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3028;

    // 0x180e4a41a: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t591;
    *(uint8_t*)0x7fff001fecb6 = t592;
    *(uint8_t*)0x7fff001fecb5 = t593;
    *(uint8_t*)0x7fff001fecb4 = t594;
    *(uint8_t*)0x7fff001fecb3 = t595;
    *(uint8_t*)0x7fff001fecb2 = t596;
    *(uint8_t*)0x7fff001fecb1 = t597;
    *(uint64_t*)0x7fff001fecb0 = v3041;

    // 0x180e4a42b: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fec97 = t565;
    *(uint8_t*)0x7fff001fec96 = t566;
    *(uint8_t*)0x7fff001fec95 = t567;
    *(uint8_t*)0x7fff001fec94 = t568;
    *(uint8_t*)0x7fff001fec93 = t569;
    *(uint8_t*)0x7fff001fec92 = t570;
    *(uint8_t*)0x7fff001fec91 = t571;
    *(uint64_t*)0x7fff001fec90 = v2958;

    // 0x180e4a463: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fec97 = t598;
    *(uint8_t*)0x7fff001fec96 = t599;
    *(uint8_t*)0x7fff001fec95 = t600;
    *(uint8_t*)0x7fff001fec94 = t601;
    *(uint8_t*)0x7fff001fec93 = t602;
    *(uint8_t*)0x7fff001fec92 = t603;
    *(uint8_t*)0x7fff001fec91 = t604;
    *(uint64_t*)0x7fff001fec90 = v2971;

    // 0x180e4a49b: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fec97 = t584;
    *(uint8_t*)0x7fff001fec96 = t585;
    *(uint8_t*)0x7fff001fec95 = t586;
    *(uint8_t*)0x7fff001fec94 = t587;
    *(uint8_t*)0x7fff001fec93 = t588;
    *(uint8_t*)0x7fff001fec92 = t589;
    *(uint8_t*)0x7fff001fec91 = t590;
    *(uint64_t*)0x7fff001fec90 = v3015;

    // 0x180e4a4d3: mov qword ptr [rdx + rcx], r11
    *(uint64_t*)0x7fff001fec90 = v2989;

    // 0x180e4a50b: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fec97 = t577;
    *(uint8_t*)0x7fff001fec96 = t578;
    *(uint8_t*)0x7fff001fec95 = t579;
    *(uint8_t*)0x7fff001fec94 = t580;
    *(uint8_t*)0x7fff001fec93 = t581;
    *(uint8_t*)0x7fff001fec92 = t582;
    *(uint8_t*)0x7fff001fec91 = t583;
    *(uint64_t*)0x7fff001fec90 = v3002;

    // 0x180e4a547: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fec97 = t605;
    *(uint8_t*)0x7fff001fec96 = t606;
    *(uint8_t*)0x7fff001fec95 = t607;
    *(uint8_t*)0x7fff001fec94 = t608;
    *(uint8_t*)0x7fff001fec93 = t609;
    *(uint8_t*)0x7fff001fec92 = t610;
    *(uint8_t*)0x7fff001fec91 = t611;
    *(uint64_t*)0x7fff001fec90 = v3366;

    // 0x180e4a57f: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fec97 = t591;
    *(uint8_t*)0x7fff001fec96 = t592;
    *(uint8_t*)0x7fff001fec95 = t593;
    *(uint8_t*)0x7fff001fec94 = t594;
    *(uint8_t*)0x7fff001fec93 = t595;
    *(uint8_t*)0x7fff001fec92 = t596;
    *(uint8_t*)0x7fff001fec91 = t597;
    *(uint64_t*)0x7fff001fec90 = v3041;

    // 0x180e4a5b7: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001fec97 = t612;
    *(uint8_t*)0x7fff001fec96 = t613;
    *(uint8_t*)0x7fff001fec95 = t614;
    *(uint8_t*)0x7fff001fec94 = t615;
    *(uint8_t*)0x7fff001fec93 = t616;
    *(uint8_t*)0x7fff001fec92 = t617;
    *(uint8_t*)0x7fff001fec91 = t618;
    *(uint64_t*)0x7fff001fec90 = v2987;

    // 0x180e4a64f: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2878;

    // 0x180e4a689: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2848;

    // 0x180e4a690: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x2f;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0xbc;
    *(uint8_t*)0x7fff001fed0c = 0xb0;
    *(uint8_t*)0x7fff001fed0b = 0x81;
    *(uint8_t*)0x7fff001fed0a = 0x4b;
    *(uint8_t*)0x7fff001fed09 = 0xfc;
    *(uint64_t*)0x7fff001fed08 = v3739;

    // 0x180e4a6b5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x2b;
    *(uint8_t*)0x7fff001fed5e = 0xcd;
    *(uint8_t*)0x7fff001fed5d = 0x3a;
    *(uint8_t*)0x7fff001fed5c = 0x7a;
    *(uint8_t*)0x7fff001fed5b = 0xf7;
    *(uint8_t*)0x7fff001fed5a = 0xbe;
    *(uint8_t*)0x7fff001fed59 = 0x7b;
    *(uint64_t*)0x7fff001fed58 = v3787;

    // 0x180e4a6c6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfbb86857357038bd;

    // 0x180e4a6d9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfbb86857357038be;

    // 0x180e4a6df: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3837;

    // 0x180e4a6f3: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2850;

    // 0x180e4a701: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3874;

    // 0x180e4a708: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x180e4a71c: mov r13d, r8d
    *(bytes<0>*)<sym> = t619;

    // 0x180e4a74e: mov ecx, eax
    *(bytes<0>*)<sym> = t620;

    // 0x180e4a77a: mov ecx, r8d
    *(bytes<0>*)<sym> = t621;

    // 0x180e4a79b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t622;
    *(uint8_t*)0x7fff001fed8e = t623;
    *(uint8_t*)0x7fff001fed8d = t624;
    *(uint8_t*)0x7fff001fed8c = t625;
    *(uint8_t*)0x7fff001fed8b = t626;
    *(uint8_t*)0x7fff001fed8a = t627;
    *(uint8_t*)0x7fff001fed89 = t628;
    *(uint64_t*)0x7fff001fed88 = v4063;

    // 0x180e4a7c6: mov ecx, eax
    *(bytes<0>*)<sym> = t629;

    // 0x180e4a7e2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t630;
    *(uint8_t*)0x7fff001fed86 = t631;
    *(uint8_t*)0x7fff001fed85 = t632;
    *(uint8_t*)0x7fff001fed84 = t633;
    *(uint8_t*)0x7fff001fed83 = t634;
    *(uint8_t*)0x7fff001fed82 = t635;
    *(uint8_t*)0x7fff001fed81 = t636;
    *(uint64_t*)0x7fff001fed80 = v4146;

    // 0x180e4a813: mov ecx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x180e4a822: movups xmmword ptr [rax + r11], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x180e4a82e: mov qword ptr [rdi + rax], r15
    *(uint64_t*)0x7fff001fec90 = v3714;

    // 0x180e4a84b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t638;
    *(uint8_t*)0x7fff001fecce = t639;
    *(uint8_t*)0x7fff001feccd = t640;
    *(uint8_t*)0x7fff001feccc = t641;
    *(uint8_t*)0x7fff001feccb = t642;
    *(uint8_t*)0x7fff001fecca = t643;
    *(uint8_t*)0x7fff001fecc9 = t644;
    *(uint64_t*)0x7fff001fecc8 = v4284;

    // 0x180e4a856: and edi, esi
    *(bytes<0>*)<sym> = t645;

    // 0x180e4a951: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xef;
    *(uint8_t*)0x7fff001fecee = 0xad;
    *(uint8_t*)0x7fff001feced = 0x73;
    *(uint8_t*)0x7fff001fecec = 0x51;
    *(uint8_t*)0x7fff001feceb = 0xdb;
    *(uint8_t*)0x7fff001fecea = 0xfe;
    *(uint8_t*)0x7fff001fece9 = 0xe6;
    *(uint64_t*)0x7fff001fece8 = v4558;

    // 0x180e4a96f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x32;
    *(uint8_t*)0x7fff001fecde = 0x46;
    *(uint8_t*)0x7fff001fecdd = 0x65;
    *(uint8_t*)0x7fff001fecdc = 0xde;
    *(uint8_t*)0x7fff001fecdb = 0x45;
    *(uint8_t*)0x7fff001fecda = 0x6d;
    *(uint8_t*)0x7fff001fecd9 = 0x2b;
    *(uint64_t*)0x7fff001fecd8 = v4598;

    // 0x180e4a9bc: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xa3;
    *(uint8_t*)0x7fff001fecfe = 0x5;
    *(uint8_t*)0x7fff001fecfd = 0x28;
    *(uint8_t*)0x7fff001fecfc = 0x57;
    *(uint8_t*)0x7fff001fecfb = 0xc1;
    *(uint8_t*)0x7fff001fecfa = 0xac;
    *(uint8_t*)0x7fff001fecf9 = 0x31;
    *(uint64_t*)0x7fff001fecf8 = v4694;

    // 0x180e4a9e9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t646;
    *(uint8_t*)0x7fff001fedf6 = t647;
    *(uint8_t*)0x7fff001fedf5 = t648;
    *(uint8_t*)0x7fff001fedf4 = t649;
    *(uint8_t*)0x7fff001fedf3 = t650;
    *(uint8_t*)0x7fff001fedf2 = t651;
    *(uint8_t*)0x7fff001fedf1 = t652;
    *(uint64_t*)0x7fff001fedf0 = v4730;

    // 0x180e4aa4b: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v4837;

    // 0x180e4aa8e: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x42;
    *(uint8_t*)0x7fff001fecc6 = 0x37;
    *(uint8_t*)0x7fff001fecc5 = 0xa3;
    *(uint8_t*)0x7fff001fecc4 = 0x46;
    *(uint8_t*)0x7fff001fecc3 = 0x2e;
    *(uint8_t*)0x7fff001fecc2 = 0xeb;
    *(uint8_t*)0x7fff001fecc1 = 0xbc;
    *(uint64_t*)0x7fff001fecc0 = v4944;

    // 0x180e4aaa7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x14;
    *(uint8_t*)0x7fff001fecbe = 0xc;
    *(uint8_t*)0x7fff001fecbd = 0xae;
    *(uint8_t*)0x7fff001fecbc = 0x84;
    *(uint8_t*)0x7fff001fecbb = 0x17;
    *(uint8_t*)0x7fff001fecba = 0x4b;
    *(uint8_t*)0x7fff001fecb9 = 0x6d;
    *(uint64_t*)0x7fff001fecb8 = v4781;

    // 0x180e4aab4: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x34b6d7f;

    // 0x180e4aacf: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x32ba105;

    // 0x180e4aaf4: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5091;

    // 0x180e4ab2f: mov ecx, esi
    *(bytes<0>*)<sym> = t653;

    // 0x180e4ab61: mov ecx, esi
    *(bytes<0>*)<sym> = t654;

    // 0x180e4ab8c: mov ecx, esi
    *(bytes<0>*)<sym> = t655;

    // 0x180e4abc2: mov ecx, esi
    *(bytes<0>*)<sym> = t656;

    // 0x180e4abfc: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xd4;
    *(uint8_t*)0x7fff001fed26 = 0x32;
    *(uint8_t*)0x7fff001fed25 = 0xc5;
    *(uint8_t*)0x7fff001fed24 = 0x85;
    *(uint8_t*)0x7fff001fed23 = 0x8;
    *(uint8_t*)0x7fff001fed22 = 0x41;
    *(uint8_t*)0x7fff001fed21 = 0x84;
    *(uint64_t*)0x7fff001fed20 = v5394;

    // 0x180e4ac12: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x2b;
    *(uint8_t*)0x7fff001fecd6 = 0xcd;
    *(uint8_t*)0x7fff001fecd5 = 0x3a;
    *(uint8_t*)0x7fff001fecd4 = 0x7a;
    *(uint8_t*)0x7fff001fecd3 = 0xf7;
    *(uint8_t*)0x7fff001fecd2 = 0xbe;
    *(uint8_t*)0x7fff001fecd1 = 0x7b;
    *(uint64_t*)0x7fff001fecd0 = v5419;

    // 0x180e4ac1c: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t657;
    *(uint8_t*)0x7fff001fed16 = t658;
    *(uint8_t*)0x7fff001fed15 = t659;
    *(uint8_t*)0x7fff001fed14 = t660;
    *(uint8_t*)0x7fff001fed13 = t661;
    *(uint8_t*)0x7fff001fed12 = t662;
    *(uint8_t*)0x7fff001fed11 = t663;
    *(uint64_t*)0x7fff001fed10 = v5438;

    // 0x180e4ac5e: mov ecx, esi
    *(bytes<0>*)<sym> = t664;

    // 0x180e4ac77: cmp r10, rcx
    *(bytes<0>*)<sym> = t665;

    // 0x180e4ac82: and ecx, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x180e4ac88: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t667;
    *(uint8_t*)0x7fff001fee16 = t668;
    *(uint8_t*)0x7fff001fee15 = t669;
    *(uint8_t*)0x7fff001fee14 = t670;
    *(uint8_t*)0x7fff001fee13 = t671;
    *(uint8_t*)0x7fff001fee12 = t672;
    *(uint8_t*)0x7fff001fee11 = t673;
    *(uint64_t*)0x7fff001fee10 = v5560;

    // 0x180e4acb0: mov ecx, esi
    *(bytes<0>*)<sym> = t674;

    // 0x180e4acdc: mov ecx, esi
    *(bytes<0>*)<sym> = t675;

    // 0x180e4ad05: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5719;

    // 0x180e4ad30: mov ecx, esi
    *(bytes<0>*)<sym> = t676;

    // 0x180e4ad4c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t677;
    *(uint8_t*)0x7fff001feda6 = t678;
    *(uint8_t*)0x7fff001feda5 = t679;
    *(uint8_t*)0x7fff001feda4 = t680;
    *(uint8_t*)0x7fff001feda3 = t681;
    *(uint8_t*)0x7fff001feda2 = t682;
    *(uint8_t*)0x7fff001feda1 = t683;
    *(uint64_t*)0x7fff001feda0 = v5797;

    // 0x180e4ad7e: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x3e;

    // 0x180e4ad85: mov ecx, esi
    *(bytes<0>*)<sym> = t684;

    // 0x180e4ada3: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t685;
    *(uint8_t*)0x7fff001fedae = t686;
    *(uint8_t*)0x7fff001fedad = t687;
    *(uint8_t*)0x7fff001fedac = t688;
    *(uint8_t*)0x7fff001fedab = t689;
    *(uint8_t*)0x7fff001fedaa = t690;
    *(uint8_t*)0x7fff001feda9 = t691;
    *(uint64_t*)0x7fff001feda8 = v5907;

    // 0x180e4add4: mov ecx, esi
    *(bytes<0>*)<sym> = t692;

    // 0x180e4add9: and r10d, r8d
    *(bytes<0>*)<sym> = t693;

    // 0x180e4addc: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t694;
    *(uint8_t*)0x7fff001fed66 = t695;
    *(uint8_t*)0x7fff001fed65 = t696;
    *(uint8_t*)0x7fff001fed64 = t697;
    *(uint8_t*)0x7fff001fed63 = t698;
    *(uint8_t*)0x7fff001fed62 = t699;
    *(uint8_t*)0x7fff001fed61 = t700;
    *(uint64_t*)0x7fff001fed60 = v5975;

    // 0x180e4aded: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t701;
    *(uint8_t*)0x7fff001fece6 = t702;
    *(uint8_t*)0x7fff001fece5 = t703;
    *(uint8_t*)0x7fff001fece4 = t704;
    *(uint8_t*)0x7fff001fece3 = t705;
    *(uint8_t*)0x7fff001fece2 = t706;
    *(uint8_t*)0x7fff001fece1 = t707;
    *(uint64_t*)0x7fff001fece0 = v6004;

    // 0x180e4aed8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6278;

    // 0x180e4af38: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcb67a920a2da2b3c;

    // 0x180e4af4c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6408;

    // 0x180e4af85: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x91;
    *(uint8_t*)0x7fff001fecf6 = 0xf1;
    *(uint8_t*)0x7fff001fecf5 = 0xba;
    *(uint8_t*)0x7fff001fecf4 = 0x60;
    *(uint8_t*)0x7fff001fecf3 = 0xe;
    *(uint8_t*)0x7fff001fecf2 = 0xc5;
    *(uint8_t*)0x7fff001fecf1 = 0x82;
    *(uint64_t*)0x7fff001fecf0 = v6483;

    // 0x180e4af92: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t708;
    *(uint8_t*)0x7fff001fedbe = t709;
    *(uint8_t*)0x7fff001fedbd = t710;
    *(uint8_t*)0x7fff001fedbc = t711;
    *(uint8_t*)0x7fff001fedbb = t712;
    *(uint8_t*)0x7fff001fedba = t713;
    *(uint8_t*)0x7fff001fedb9 = t714;
    *(uint64_t*)0x7fff001fedb8 = v6310;

    // 0x180e4afb4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t715;
    *(uint8_t*)0x7fff001fedb6 = t716;
    *(uint8_t*)0x7fff001fedb5 = t717;
    *(uint8_t*)0x7fff001fedb4 = t718;
    *(uint8_t*)0x7fff001fedb3 = t719;
    *(uint8_t*)0x7fff001fedb2 = t720;
    *(uint8_t*)0x7fff001fedb1 = t721;
    *(uint64_t*)0x7fff001fedb0 = v6553;

    // 0x180e4afcc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6578;

    // 0x180e4b004: mov ecx, esi
    *(bytes<0>*)<sym> = t722;

    // 0x180e4b040: mov ecx, esi
    *(bytes<0>*)<sym> = t723;

    // 0x180e4b07f: mov ecx, esi
    *(bytes<0>*)<sym> = t724;

    // 0x180e4b0a5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6821;

    // 0x180e4b0da: mov ecx, esi
    *(bytes<0>*)<sym> = t725;

    // 0x180e4b0f5: cmp r10, rcx
    *(bytes<0>*)<sym> = t726;

    // 0x180e4b11b: mov ecx, esi
    *(bytes<0>*)<sym> = t727;

    // 0x180e4b133: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t728;
    *(uint8_t*)0x7fff001fed96 = t729;
    *(uint8_t*)0x7fff001fed95 = t730;
    *(uint8_t*)0x7fff001fed94 = t731;
    *(uint8_t*)0x7fff001fed93 = t732;
    *(uint8_t*)0x7fff001fed92 = t733;
    *(uint8_t*)0x7fff001fed91 = t734;
    *(uint64_t*)0x7fff001fed90 = v7006;

    // 0x180e4b17f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6988;

    // 0x180e4b186: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t735;
    *(uint8_t*)0x7fff001fedee = t736;
    *(uint8_t*)0x7fff001feded = t737;
    *(uint8_t*)0x7fff001fedec = t738;
    *(uint8_t*)0x7fff001fedeb = t739;
    *(uint8_t*)0x7fff001fedea = t740;
    *(uint8_t*)0x7fff001fede9 = t741;
    *(uint64_t*)0x7fff001fede8 = v7135;

    // 0x180e4b1b1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7186;

    // 0x180e4b1cd: mov edx, eax
    *(bytes<0>*)<sym> = t742;

    // 0x180e4b1d2: movzx edx, dl
    *(bytes<0>*)<sym> = t743;
    *(bytes<0>*)<sym> = t744;

    // 0x180e4b1d9: and edx, eax
    *(bytes<0>*)<sym> = t745;

    // 0x180e4b1db: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t746;
    *(uint8_t*)0x7fff001feda6 = t747;
    *(uint8_t*)0x7fff001feda5 = t748;
    *(uint8_t*)0x7fff001feda4 = t749;
    *(uint8_t*)0x7fff001feda3 = t750;
    *(uint8_t*)0x7fff001feda2 = t751;
    *(uint8_t*)0x7fff001feda1 = t752;
    *(uint64_t*)0x7fff001feda0 = v7226;

    // 0x180e4b21f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t753;
    *(uint8_t*)0x7fff001fede6 = t754;
    *(uint8_t*)0x7fff001fede5 = t755;
    *(uint8_t*)0x7fff001fede4 = t756;
    *(uint8_t*)0x7fff001fede3 = t757;
    *(uint8_t*)0x7fff001fede2 = t758;
    *(uint8_t*)0x7fff001fede1 = t759;
    *(uint64_t*)0x7fff001fede0 = v7333;

    // 0x180e4b2a1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t760;
    *(uint8_t*)0x7fff001fed06 = t761;
    *(uint8_t*)0x7fff001fed05 = t762;
    *(uint8_t*)0x7fff001fed04 = t763;
    *(uint8_t*)0x7fff001fed03 = t764;
    *(uint8_t*)0x7fff001fed02 = t765;
    *(uint8_t*)0x7fff001fed01 = t766;
    *(uint64_t*)0x7fff001fed00 = v7453;

    // 0x180e4b310: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t767;
    *(uint8_t*)0x7fff001fedb6 = t768;
    *(uint8_t*)0x7fff001fedb5 = t769;
    *(uint8_t*)0x7fff001fedb4 = t770;
    *(uint8_t*)0x7fff001fedb3 = t771;
    *(uint8_t*)0x7fff001fedb2 = t772;
    *(uint8_t*)0x7fff001fedb1 = t773;
    *(uint64_t*)0x7fff001fedb0 = v7613;

    // 0x180e4b38f: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t774;
    *(uint8_t*)0x7fff001fedbe = t775;
    *(uint8_t*)0x7fff001fedbd = t776;
    *(uint8_t*)0x7fff001fedbc = t777;
    *(uint8_t*)0x7fff001fedbb = t778;
    *(uint8_t*)0x7fff001fedba = t779;
    *(uint8_t*)0x7fff001fedb9 = t780;
    *(uint64_t*)0x7fff001fedb8 = v7792;

    // 0x180e4b428: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t781;
    *(uint8_t*)0x7fff001fed9e = t782;
    *(uint8_t*)0x7fff001fed9d = t783;
    *(uint8_t*)0x7fff001fed9c = t784;
    *(uint8_t*)0x7fff001fed9b = t785;
    *(uint8_t*)0x7fff001fed9a = t786;
    *(uint8_t*)0x7fff001fed99 = t787;
    *(uint64_t*)0x7fff001fed98 = v8005;

    // 0x180e4b484: movzx eax, dl
    *(bytes<0>*)<sym> = t788;
    *(bytes<0>*)<sym> = t789;

    // 0x180e4b4ba: mov ecx, edx
    *(bytes<0>*)<sym> = t790;

    // 0x180e4b4c2: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t791;
    *(uint8_t*)0x7fff001fee06 = t792;
    *(uint8_t*)0x7fff001fee05 = t793;
    *(uint8_t*)0x7fff001fee04 = t794;
    *(uint8_t*)0x7fff001fee03 = t795;
    *(uint8_t*)0x7fff001fee02 = t796;
    *(uint8_t*)0x7fff001fee01 = t797;
    *(uint64_t*)0x7fff001fee00 = v8174;

    // 0x180e4b4ef: mov ecx, edx
    *(bytes<0>*)<sym> = t798;

    // 0x180e4b52f: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint32_t*)0x7fff001fed78 = 0x1ff000;

    // 0x180e4b535: lea ecx, [r9 + r12]
    *(bytes<0>*)<sym> = t799;

    // 0x180e4b539: and ecx, esi
    *(bytes<0>*)<sym> = t800;

    // 0x180e4b549: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x1f;
    *(uint8_t*)0x7fff001fee0d = 0xf8;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x1ff800;

    // 0x180e4b555: cmp edx, ecx
    *(bytes<0>*)<sym> = t801;

    // 0x180e4b55a: add eax, ebx
    *(bytes<0>*)<sym> = t802;

    // 0x180e4b55c: lea esi, [rax + r11]
    *(bytes<0>*)<sym> = t803;

    // 0x180e4b56f: and r8d, esi
    *(bytes<0>*)<sym> = t804;

    // 0x180e4b57f: mov dword ptr [rbp - 0xb0], r15d
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x1f;

    // 0x180e4b58f: cmp edi, r8d
    *(bytes<0>*)<sym> = t805;

    // 0x180e4b599: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t806;

    // 0x180e4b5a2: mov eax, r8d
    *(bytes<0>*)<sym> = t807;

    // 0x180e4b5a5: and eax, ebx
    *(bytes<0>*)<sym> = t808;

    // 0x180e4b5a7: or eax, esi
    *(bytes<0>*)<sym> = t809;

    // 0x180e4b5a9: add eax, edx
    *(bytes<0>*)<sym> = t810;

    // 0x180e4b5ab: lea edx, [rax + r14]
    *(bytes<0>*)<sym> = t811;

    // 0x180e4b5ca: and edi, edx
    *(bytes<0>*)<sym> = t812;

    // 0x180e4b5d3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8547;

    // 0x180e4b5de: xor r9d, edx
    *(bytes<0>*)<sym> = t813;

    // 0x180e4b5e1: cmp r15d, edi
    *(bytes<0>*)<sym> = t814;

    // 0x180e4b5ed: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t815;

    // 0x180e4b5fd: movzx eax, al
    *(bytes<0>*)<sym> = t816;
    *(bytes<0>*)<sym> = t817;

    // 0x180e4b67a: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8765;

    // 0x180e4b68f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t818;
    *(uint8_t*)0x7fff001fedc6 = t819;
    *(uint8_t*)0x7fff001fedc5 = t820;
    *(uint8_t*)0x7fff001fedc4 = t821;
    *(uint8_t*)0x7fff001fedc3 = t822;
    *(uint8_t*)0x7fff001fedc2 = t823;
    *(uint8_t*)0x7fff001fedc1 = t824;
    *(uint64_t*)0x7fff001fedc0 = v8796;

    // 0x180e4b6a8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t825;
    *(uint8_t*)0x7fff001fedce = t826;
    *(uint8_t*)0x7fff001fedcd = t827;
    *(uint8_t*)0x7fff001fedcc = t828;
    *(uint8_t*)0x7fff001fedcb = t829;
    *(uint8_t*)0x7fff001fedca = t830;
    *(uint8_t*)0x7fff001fedc9 = t831;
    *(uint64_t*)0x7fff001fedc8 = v8831;

    // 0x180e4b6d1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xd4;
    *(uint8_t*)0x7fff001fedd6 = 0x32;
    *(uint8_t*)0x7fff001fedd5 = 0xc5;
    *(uint8_t*)0x7fff001fedd4 = 0x85;
    *(uint8_t*)0x7fff001fedd3 = 0x8;
    *(uint8_t*)0x7fff001fedd2 = 0x41;
    *(uint8_t*)0x7fff001fedd1 = 0x84;
    *(uint64_t*)0x7fff001fedd0 = v8871;

    // 0x180e4b6dd: lea r13d, [rax + r12]
    *(bytes<0>*)<sym> = t832;

    // 0x180e4b6e7: and r13d, r8d
    *(bytes<0>*)<sym> = t833;

    // 0x180e4b6f3: cmp dword ptr [rbp - 0xb8], r13d
    *(bytes<0>*)<sym> = t834;

    // 0x180e4b6fd: add edi, ecx
    *(bytes<0>*)<sym> = t835;

    // 0x180e4b6ff: add r11d, edi
    *(bytes<0>*)<sym> = t836;

    // 0x180e4b70c: and ebx, r8d
    *(bytes<0>*)<sym> = t837;

    // 0x180e4b71f: cmp dword ptr [rbp - 0x24], ebx
    *(bytes<0>*)<sym> = t838;

    // 0x180e4b73e: mov qword ptr [rbx + r8], r15
    *(uint8_t*)0x7fff001fec97 = 0x2b;
    *(uint8_t*)0x7fff001fec96 = 0xcd;
    *(uint8_t*)0x7fff001fec95 = 0x3a;
    *(uint8_t*)0x7fff001fec94 = 0x7a;
    *(uint8_t*)0x7fff001fec93 = 0xf7;
    *(uint8_t*)0x7fff001fec92 = 0xbe;
    *(uint8_t*)0x7fff001fec91 = 0x7b;
    *(uint64_t*)0x7fff001fec90 = v9009;

    // 0x180e4b745: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t839;

    // 0x180e4b74f: mov r12d, r15d
    *(bytes<0>*)<sym> = t840;

    // 0x180e4b752: and r12d, ecx
    *(bytes<0>*)<sym> = t841;

    // 0x180e4b755: or r12d, r10d
    *(bytes<0>*)<sym> = t842;

    // 0x180e4b758: add r12d, r9d
    *(bytes<0>*)<sym> = t843;

    // 0x180e4b768: add r14d, r12d
    *(bytes<0>*)<sym> = t844;

    // 0x180e4b76b: and r11d, r14d
    *(bytes<0>*)<sym> = t845;

    // 0x180e4b779: xor eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t846;

    // 0x180e4b77f: cmp dword ptr [rbp - 0xb0], r11d
    *(bytes<0>*)<sym> = t847;

    // 0x180e4b791: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t848;
    *(uint8_t*)0x7fff001fee46 = t849;
    *(uint8_t*)0x7fff001fee45 = t850;
    *(uint8_t*)0x7fff001fee44 = t851;
    *(uint8_t*)0x7fff001fee43 = t852;
    *(uint8_t*)0x7fff001fee42 = t853;
    *(uint8_t*)0x7fff001fee41 = t854;
    *(uint64_t*)0x7fff001fee40 = v9131;

    // 0x180e4b798: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t855;
    *(uint8_t*)0x7fff001fee4e = t856;
    *(uint8_t*)0x7fff001fee4d = t857;
    *(uint8_t*)0x7fff001fee4c = t858;
    *(uint8_t*)0x7fff001fee4b = t859;
    *(uint8_t*)0x7fff001fee4a = t860;
    *(uint8_t*)0x7fff001fee49 = t861;
    *(uint64_t*)0x7fff001fee48 = v9144;

    // 0x180e4b7a0: mov qword ptr [rdi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t862;
    *(uint8_t*)0x7fff001fee7e = t863;
    *(uint8_t*)0x7fff001fee7d = t864;
    *(uint8_t*)0x7fff001fee7c = t865;
    *(uint8_t*)0x7fff001fee7b = t866;
    *(uint8_t*)0x7fff001fee7a = t867;
    *(uint8_t*)0x7fff001fee79 = t868;
    *(uint64_t*)0x7fff001fee78 = v9157;

    // 0x180e4b7a8: mov qword ptr [rdi + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t869;
    *(uint8_t*)0x7fff001feebe = t870;
    *(uint8_t*)0x7fff001feebd = t871;
    *(uint8_t*)0x7fff001feebc = t872;
    *(uint8_t*)0x7fff001feebb = t873;
    *(uint8_t*)0x7fff001feeba = t874;
    *(uint8_t*)0x7fff001feeb9 = t875;
    *(uint64_t*)0x7fff001feeb8 = v9170;

    // 0x180e4b7b3: mov qword ptr [rdi + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t876;
    *(uint8_t*)0x7fff001feec6 = t877;
    *(uint8_t*)0x7fff001feec5 = t878;
    *(uint8_t*)0x7fff001feec4 = t879;
    *(uint8_t*)0x7fff001feec3 = t880;
    *(uint8_t*)0x7fff001feec2 = t881;
    *(uint8_t*)0x7fff001feec1 = t882;
    *(uint64_t*)0x7fff001feec0 = v9183;

    // 0x180e4b7be: mov qword ptr [rdi + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t883;
    *(uint8_t*)0x7fff001feee6 = t884;
    *(uint8_t*)0x7fff001feee5 = t885;
    *(uint8_t*)0x7fff001feee4 = t886;
    *(uint8_t*)0x7fff001feee3 = t887;
    *(uint8_t*)0x7fff001feee2 = t888;
    *(uint8_t*)0x7fff001feee1 = t889;
    *(uint64_t*)0x7fff001feee0 = v9196;

    // 0x180e4b7c5: mov qword ptr [rdi + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t890;
    *(uint8_t*)0x7fff001fef06 = t891;
    *(uint8_t*)0x7fff001fef05 = t892;
    *(uint8_t*)0x7fff001fef04 = t893;
    *(uint8_t*)0x7fff001fef03 = t894;
    *(uint8_t*)0x7fff001fef02 = t895;
    *(uint8_t*)0x7fff001fef01 = t896;
    *(uint64_t*)0x7fff001fef00 = v8731;

    // 0x180e4b7d0: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t897;
    *(uint8_t*)0x7fff001fef3e = t898;
    *(uint8_t*)0x7fff001fef3d = t899;
    *(uint8_t*)0x7fff001fef3c = t900;
    *(uint8_t*)0x7fff001fef3b = t901;
    *(uint8_t*)0x7fff001fef3a = t902;
    *(uint8_t*)0x7fff001fef39 = t903;
    *(uint64_t*)0x7fff001fef38 = v9220;

    // 0x180e4b7db: mov qword ptr [rdi + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t904;
    *(uint8_t*)0x7fff001fef7e = t905;
    *(uint8_t*)0x7fff001fef7d = t906;
    *(uint8_t*)0x7fff001fef7c = t907;
    *(uint8_t*)0x7fff001fef7b = t908;
    *(uint8_t*)0x7fff001fef7a = t909;
    *(uint8_t*)0x7fff001fef79 = t910;
    *(uint64_t*)0x7fff001fef78 = v9233;

    // 0x180e4b7eb: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t911;

    // 0x180e4b7fc: movzx eax, cl
    *(bytes<0>*)<sym> = t912;
    *(bytes<0>*)<sym> = t913;

    // 0x180e4b856: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t914;
    *(uint8_t*)0x7fff001fed4e = t915;
    *(uint8_t*)0x7fff001fed4d = t916;
    *(uint8_t*)0x7fff001fed4c = t917;
    *(uint8_t*)0x7fff001fed4b = t918;
    *(uint8_t*)0x7fff001fed4a = t919;
    *(uint8_t*)0x7fff001fed49 = t920;
    *(uint64_t*)0x7fff001fed48 = v9371;

    // 0x180e4b942: mov qword ptr [rdx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t921;
    *(uint8_t*)0x7fff001fefb6 = t922;
    *(uint8_t*)0x7fff001fefb5 = t923;
    *(uint8_t*)0x7fff001fefb4 = t924;
    *(uint8_t*)0x7fff001fefb3 = t925;
    *(uint8_t*)0x7fff001fefb2 = t926;
    *(uint8_t*)0x7fff001fefb1 = t927;
    *(uint64_t*)0x7fff001fefb0 = v9647;

    // 0x180e4b99d: mov qword ptr [rdx + 0x178], r12
    *(uint8_t*)0x7fff001fefbf = t928;
    *(uint8_t*)0x7fff001fefbe = t929;
    *(uint8_t*)0x7fff001fefbd = t930;
    *(uint8_t*)0x7fff001fefbc = t931;
    *(uint8_t*)0x7fff001fefbb = t932;
    *(uint8_t*)0x7fff001fefba = t933;
    *(uint8_t*)0x7fff001fefb9 = t934;
    *(uint64_t*)0x7fff001fefb8 = v9746;

    // 0x180e4ba1e: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t935;
    *(uint8_t*)0x7fff001fefde = t936;
    *(uint8_t*)0x7fff001fefdd = t937;
    *(uint8_t*)0x7fff001fefdc = t938;
    *(uint8_t*)0x7fff001fefdb = t939;
    *(uint8_t*)0x7fff001fefda = t940;
    *(uint8_t*)0x7fff001fefd9 = t941;
    *(uint64_t*)0x7fff001fefd8 = v9887;

    // 0x180e4ba2f: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd9;
    *(uint8_t*)0x7fff001fefe6 = 0xc;
    *(uint8_t*)0x7fff001fefe5 = 0xdc;
    *(uint8_t*)0x7fff001fefe4 = 0xa2;
    *(uint8_t*)0x7fff001fefe3 = 0xb2;
    *(uint8_t*)0x7fff001fefe2 = 0xbe;
    *(uint8_t*)0x7fff001fefe1 = 0x44;
    *(uint64_t*)0x7fff001fefe0 = v9908;

    // 0x180e4ba4a: mov qword ptr [r8 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xff;
    *(uint8_t*)0x7fff001fefee = 0xd4;
    *(uint8_t*)0x7fff001fefed = 0x22;
    *(uint8_t*)0x7fff001fefec = 0x90;
    *(uint8_t*)0x7fff001fefeb = 0xb3;
    *(uint8_t*)0x7fff001fefea = 0xeb;
    *(uint8_t*)0x7fff001fefe9 = 0xc7;
    *(uint64_t*)0x7fff001fefe8 = v9931;

    // 0x1803a0fd5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x1803a0fda;

    // 0x1803a0fe2: call 0x1800f371e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x1803a0fe7;

    // 0x1800f371e: push rsi
    *(uint8_t*)0x7fff001feff7 = t942;
    *(uint8_t*)0x7fff001feff6 = t943;
    *(uint8_t*)0x7fff001feff5 = t944;
    *(uint8_t*)0x7fff001feff4 = t945;
    *(uint8_t*)0x7fff001feff3 = t946;
    *(uint8_t*)0x7fff001feff2 = t947;
    *(uint8_t*)0x7fff001feff1 = t948;
    *(uint64_t*)0x7fff001feff0 = v10160;

    // 0xd9115730d81878b2: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t949;
    *(uint8_t*)0x600000000400 = t949;

    // 0xd9115730d81878b4: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t950;
    *(uint8_t*)0x600000000400 = t950;

    // 0xd9115730d81878b6: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t951;
    *(uint8_t*)0x600000000400 = t951;

    // 0xd9115730d81878b8: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t952;
    *(uint8_t*)0x600000000400 = t952;

    // 0xd9115730d81878ba: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t953;
    *(uint8_t*)0x600000000400 = t953;

    // 0xd9115730d81878bc: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t954;
    *(uint8_t*)0x600000000400 = t954;

    // 0xd9115730d81878be: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t955;
    *(uint8_t*)0x600000000400 = t955;

    // 0xd9115730d81878c0: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t956;
    *(uint8_t*)0x600000000400 = t956;

    // 0xd9115730d81878c2: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t957;
    *(uint8_t*)0x600000000400 = t957;

    // 0xd9115730d81878c4: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t958;
    *(uint8_t*)0x600000000400 = t958;

    // 0xd9115730d81878c6: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t959;
    *(uint8_t*)0x600000000400 = t959;

    // 0xd9115730d81878c8: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t960;
    *(uint8_t*)0x600000000400 = t960;

    // 0xd9115730d81878ca: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t961;
    *(uint8_t*)0x600000000400 = t961;

    // 0xd9115730d81878cc: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t962;
    *(uint8_t*)0x600000000400 = t962;

    // 0xd9115730d81878ce: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t963;
    *(uint8_t*)0x600000000400 = t963;

    // 0xd9115730d81878d0: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t964;
    *(uint8_t*)0x600000000400 = t964;

    // 0xd9115730d81878d2: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t965;
    *(uint8_t*)0x600000000400 = t965;

    // 0xd9115730d81878d4: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t966;
    *(uint8_t*)0x600000000400 = t966;

    // 0xd9115730d81878d6: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t967;
    *(uint8_t*)0x600000000400 = t967;

    // 0xd9115730d81878d8: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t968;
    *(uint8_t*)0x600000000400 = t968;

    // 0xd9115730d81878da: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t969;
    *(uint8_t*)0x600000000400 = t969;

    // 0xd9115730d81878dc: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t970;
    *(uint8_t*)0x600000000400 = t970;

    // 0xd9115730d81878de: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t971;
    *(uint8_t*)0x600000000400 = t971;

    // 0xd9115730d81878e0: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t972;
    *(uint8_t*)0x600000000400 = t972;

    // 0xd9115730d81878e2: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t973;
    *(uint8_t*)0x600000000400 = t973;

    // 0xd9115730d81878e4: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t974;
    *(uint8_t*)0x600000000400 = t974;

    // 0xd9115730d81878e6: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t975;
    *(uint8_t*)0x600000000400 = t975;

    // 0xd9115730d81878e8: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t976;
    *(uint8_t*)0x600000000400 = t976;

    // 0xd9115730d81878ea: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t977;
    *(uint8_t*)0x600000000400 = t977;

    // 0xd9115730d81878ec: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t978;
    *(uint8_t*)0x600000000400 = t978;

    // 0xd9115730d81878ee: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t979;
    *(uint8_t*)0x600000000400 = t979;

    // 0xd9115730d81878f0: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t980;
    *(uint8_t*)0x600000000400 = t980;

    // 0xd9115730d81878f2: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t981;
    *(uint8_t*)0x600000000400 = t981;

    // 0xd9115730d81878f4: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t982;
    *(uint8_t*)0x600000000400 = t982;

    // 0xd9115730d81878f6: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t983;
    *(uint8_t*)0x600000000400 = t983;

    // 0xd9115730d81878f8: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t984;
    *(uint8_t*)0x600000000400 = t984;

    // 0xd9115730d81878fa: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t985;
    *(uint8_t*)0x600000000400 = t985;

    // 0xd9115730d81878fc: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t986;
    *(uint8_t*)0x600000000400 = t986;

    // 0xd9115730d81878fe: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t987;
    *(uint8_t*)0x600000000400 = t987;

    // 0xd9115730d8187900: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t988;
    *(uint8_t*)0x600000000400 = t988;

    // 0xd9115730d8187902: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t989;
    *(uint8_t*)0x600000000400 = t989;
```
