# Devirtualized pseudocode — chain bdll_1803c9da3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c9da3` |
| seed | `0xc79a4373df8594c` |
| insns_emulated | `4000` |
| expected_insns | `1362` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1420` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1275 |
| raw mem_writes | 6547 |
| stmts after lifting | 7822 |
| constant-only writes before fold | 6515 |
| constant-only writes after fold  | 6515 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 5946 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1422
```

## CSE common sub-expressions

```
    t1 = (v2888 - v2794)
    t2 = (v2890 - v2815)
    t3 = (v2906 + v2898)
    t4 = (v2950 - v2916)
    t5 = (v2966 + v2958)
    t6 = (v2815 + v2794)
    t7 = (v2991 + v2916)
    t8 = (v3035 - v3028)
    t9 = (v3045 + v3037)
   t10 = (v3905 ^ v3903)
   t11 = (v3907 * v3903)
   t12 = (v3918 >> 0x3c)
   t13 = (v3927 >> 0x20)
   t14 = (v3929 >> (zext<64>(extract<7:0>(v3920)) & 0x3f))
   t15 = (v3936 ^ v3914)
   t16 = (v3952 ^ v3950)
   t17 = (v3954 * v3950)
   t18 = (v3965 >> 0x3c)
   t19 = (v3974 >> 0x20)
   t20 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t21 = (v3943 * v3903)
   t22 = (v3983 ^ v3961)
   t23 = (v3994 * v3950)
   t24 = (v4001 ^ v3990)
   t25 = (v4014 ^ v4012)
   t26 = (v4016 * v4012)
   t27 = (v4027 >> 0x3c)
   t28 = (v4036 >> 0x20)
   t29 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t30 = (v4052 ^ v4005)
   t31 = (v4045 ^ v4023)
   t32 = (v4074 * v4012)
   t33 = (v4081 ^ v3990)
   t34 = (v4092 ^ v4085)
   t35 = (v4161 | v4094)
   t36 = concat(extract<63:8>(v4094), ((v4168 == 1) ? 0x1 : 0x0))
   t37 = (v4174 ^ v4172)
   t38 = (v4176 * v4172)
   t39 = (v4187 >> 0x3c)
   t40 = (v4196 >> 0x20)
   t41 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
   t42 = (v4205 ^ v4183)
   t43 = (v4212 * v4172)
   t44 = concat(extract<63:8>(v4094), (((v4168 == 1) ? 0x1 : 0x0) & 0x1))
   t45 = (v4219 ^ v3990)
   t46 = (v4237 ^ v4230)
   t47 = concat(0x0, ((v4251 == 1) ? 0x1 : 0x0))
   t48 = (v2792 ^ v4266)
   t49 = (v4268 * v4266)
   t50 = (v4279 >> 0x3c)
   t51 = (v4288 >> 0x20)
   t52 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t53 = zext<?>(v4305)
   t54 = zext<?>(v4308)
   t55 = (v4297 ^ v4275)
   t56 = (v4327 * v4266)
   t57 = (v4334 ^ v3990)
   t58 = (v4338 - v3895)
   t59 = (v4345 - v4157)
   t60 = (v4401 + v4353)
   t61 = (v4403 * v4309)
   t62 = (v4556 + v4157)
   t63 = (v4571 + v3895)
   t64 = (v4581 - v4573)
   t65 = (v4849 - v4556)
   t66 = (v4875 + v4867)
   t67 = (v4573 + v4885)
   t68 = (v4903 + v4895)
   t69 = (v4936 | v4094)
   t70 = (v4709 + v4928)
   t71 = concat(extract<63:8>(v4867), 0x0)
   t72 = (v4938 | v4054)
   t73 = concat(extract<63:8>(v5002), ((v5007 == 0) ? 0x1 : 0x0))
   t74 = concat(extract<63:8>(v5002), (((v5007 == 0) ? 0x1 : 0x0) & 0xee))
   t75 = zext<?>(v5053)
   t76 = zext<?>(v5056)
   t77 = (v5086 * v5075)
   t78 = (v5090 + v5084)
   t79 = (v5132 & 0xffffffffffffff00)
   t80 = (v5141 | v5134)
   t81 = (v5152 * v5143)
   t82 = (v5154 - v5130)
   t83 = (v5150 * v5158)
   t84 = (v5224 * v5158)
   t85 = (v5158 + v5170)
   t86 = (v5220 - v5170)
   t87 = (v5226 - v5256)
   t88 = (v5274 + v5256)
   t89 = (v5230 + v5278)
   t90 = (v5238 - v5278)
   t91 = -(v5286)
   t92 = (v5310 * v5318)
   t93 = (v5294 + v5320)
   t94 = (v5302 - v5320)
   t95 = (v5551 * v5318)
   t96 = (v5543 - v5559)
   t97 = (v5563 + v5571)
   t98 = (v5593 + v5559)
   t99 = (v5617 + v5609)
  t100 = (v5619 + v4945)
  t101 = (v5683 * v5670)
  t102 = (v5702 & v5700)
  t103 = (0x50 + v5685)
  t104 = (v5711 & v5700)
  t105 = (v5685 >> 0x28)
  t106 = zext<?>(v5735)
  t107 = zext<?>(v5738)
  t108 = (v5739 << 0x28)
  t109 = (v5747 | v5713)
  t110 = (v5793 - v5754)
  t111 = (v5880 ^ v5878)
  t112 = (v5882 * v5878)
  t113 = (v5893 >> 0x3c)
  t114 = (v5902 >> 0x20)
  t115 = (v5904 >> (zext<64>(extract<7:0>(v5895)) & 0x3f))
  t116 = (v5911 ^ v5889)
  t117 = (v5918 * v5878)
  t118 = (v5931 ^ v5929)
  t119 = (v5933 * v5929)
  t120 = (v5944 >> 0x3c)
  t121 = (v5953 >> 0x20)
  t122 = (v5955 >> (zext<64>(extract<7:0>(v5946)) & 0x3f))
  t123 = (v5962 ^ v5940)
  t124 = (v5969 * v5929)
  t125 = (v5976 ^ v5925)
  t126 = (v5987 ^ v5980)
  t127 = (v5998 ^ v5996)
  t128 = (v6011 * v5996)
  t129 = (v6022 >> 0x3c)
  t130 = (v6031 >> 0x20)
  t131 = (v6033 >> (zext<64>(extract<7:0>(v6024)) & 0x3f))
  t132 = (v6040 ^ v6018)
  t133 = (v6047 * v5996)
  t134 = (v6054 ^ v5925)
  t135 = (v6065 ^ v6058)
  t136 = (v6067 | v5989)
  t137 = concat(0x0, ((v6086 == 1) ? 0x1 : 0x0))
  t138 = (v5876 ^ v6090)
  t139 = (v6092 * v6090)
  t140 = (v6103 >> 0x3c)
  t141 = (v6112 >> 0x20)
  t142 = (v6114 >> (zext<64>(extract<7:0>(v6105)) & 0x3f))
  t143 = (v6121 ^ v6099)
  t144 = (v6128 * v6090)
  t145 = (v6135 ^ v5925)
  t146 = concat(0x0, ((v6154 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6160)
  t148 = (v6194 ^ v2247)
  t149 = (v6235 * v6248)
  t150 = (v6250 + v2051)
  t151 = (v6273 * v6168)
  t152 = (v6275 + v2234)
  t153 = (0x40 + v6300)
  t154 = (v6302 & v6304)
  t155 = zext<?>(v6321)
  t156 = zext<?>(v6324)
  t157 = (v6325 << 0x28)
  t158 = (v6458 | v6306)
  t159 = (v6474 - v6465)
  t160 = (0x30 + v6300)
  t161 = (v6509 & v6304)
  t162 = zext<?>(v6526)
  t163 = (v6527 << 0x28)
  t164 = (v6535 | v6511)
  t165 = (0x18 + v6385)
  t166 = (v6560 & v6304)
  t167 = (v6571 - v6542)
  t168 = (v6585 >> 0x28)
  t169 = zext<?>(v6615)
  t170 = (v6616 << 0x28)
  t171 = (v6643 | v6562)
  t172 = (v6657 - v6650)
  t173 = (v6733 + v6587)
  t174 = (v6740 - v6650)
  t175 = (v6748 - v6669)
  t176 = (v6764 + v6756)
  t177 = (v6650 + v6669)
  t178 = (v6774 + v6782)
  t179 = (v6659 - v6669)
  t180 = (v6824 - v6782)
  t181 = (v6889 ^ v6887)
  t182 = (v6891 * v6887)
  t183 = (v6902 >> 0x3c)
  t184 = (v6911 >> 0x20)
  t185 = (v6913 >> (zext<64>(extract<7:0>(v6904)) & 0x3f))
  t186 = (v6920 ^ v6898)
  t187 = (v6927 * v6887)
  t188 = (v6934 ^ v5925)
  t189 = (v6962 ^ v6958)
  t190 = (v6964 * v6958)
  t191 = (v6975 >> 0x3c)
  t192 = (v6984 >> 0x20)
  t193 = (v6986 >> (zext<64>(extract<7:0>(v6977)) & 0x3f))
  t194 = (v6993 ^ v6971)
  t195 = (v7009 ^ v7007)
  t196 = (v7011 * v7007)
  t197 = (v7022 >> 0x3c)
  t198 = (v7031 >> 0x20)
  t199 = (v7033 >> (zext<64>(extract<7:0>(v7024)) & 0x3f))
  t200 = (v7000 * v6958)
  t201 = (v7040 ^ v7018)
  t202 = (v7051 * v7007)
  t203 = (v7062 + v6945)
  t204 = (v7064 * v6161)
  t205 = (v7087 - v7072)
  t206 = (v7058 ^ v7047)
  t207 = concat(0x7fff001fec, ((v7129 == 1) ? 0x1 : 0x0))
  t208 = (v7139 ^ v7137)
  t209 = (v7141 * v7137)
  t210 = (v7152 >> 0x3c)
  t211 = (v7161 >> 0x20)
  t212 = (v7163 >> (zext<64>(extract<7:0>(v7154)) & 0x3f))
  t213 = (v7170 ^ v7148)
  t214 = (v7177 * v7137)
  t215 = (v7184 ^ v7047)
  t216 = concat(0x0, ((v7203 == 1) ? 0x1 : 0x0))
  t217 = (v7213 ^ v7211)
  t218 = (v7215 * v7211)
  t219 = (v7226 >> 0x3c)
  t220 = (v7235 >> 0x20)
  t221 = (v7237 >> (zext<64>(extract<7:0>(v7228)) & 0x3f))
  t222 = (v7244 ^ v7222)
  t223 = (v7251 * v7211)
  t224 = (v7258 ^ v7047)
  t225 = concat(0xaf56008b3d949a, ((v7277 == 1) ? 0x1 : 0x0))
  t226 = (v7287 ^ v7285)
  t227 = (v7289 * v7285)
  t228 = (v7300 >> 0x3c)
  t229 = (v7309 >> 0x20)
  t230 = (v7311 >> (zext<64>(extract<7:0>(v7302)) & 0x3f))
  t231 = (v7318 ^ v7296)
  t232 = (v7325 * v7285)
  t233 = (v7332 ^ v7047)
  t234 = (v7110 + v7072)
  t235 = (v7362 - v7354)
  t236 = (v7372 + v7364)
  t237 = zext<?>(v7382)
  t238 = concat(extract<63:8>(v7383), (((v7203 == 1) ? 0x1 : 0x0) & ((v7129 == 1) ? 0x1 : 0x0)))
  t239 = concat(extract<63:8>(v7383), ((((v7203 == 1) ? 0x1 : 0x0) & ((v7129 == 1) ? 0x1 : 0x0)) & ((v7277 == 1) ? 0x1 : 0x0)))
  t240 = zext<?>(v7400)
  t241 = zext<?>(v7403)
  t242 = (v7374 * v7404)
  t243 = (v7422 + v7354)
  t244 = (v7562 - v7466)
  t245 = (v7864 - v7466)
  t246 = (v7871 - v7585)
  t247 = (v7889 ^ v7887)
  t248 = (v7891 * v7887)
  t249 = (v7902 >> 0x3c)
  t250 = (v7911 >> 0x20)
  t251 = (v7913 >> (zext<64>(extract<7:0>(v7904)) & 0x3f))
  t252 = (v7927 + v7879)
  t253 = (v7920 ^ v7898)
  t254 = (v7937 * v7887)
  t255 = (v7950 ^ v7948)
  t256 = (v7952 * v7948)
  t257 = (v7963 >> 0x3c)
  t258 = (v7972 >> 0x20)
  t259 = (v7974 >> (zext<64>(extract<7:0>(v7965)) & 0x3f))
  t260 = (v7981 ^ v7959)
  t261 = (v7988 * v7948)
  t262 = (v7995 ^ v7944)
  t263 = (v8006 ^ v7999)
  t264 = (v8017 ^ v8015)
  t265 = (v8019 * v8015)
  t266 = (v8030 >> 0x3c)
  t267 = (v8039 >> 0x20)
  t268 = (v8041 >> (zext<64>(extract<7:0>(v8032)) & 0x3f))
  t269 = (v8048 ^ v8026)
  t270 = (v8055 * v8015)
  t271 = (v8062 ^ v7944)
  t272 = (v8075 ^ v8073)
  t273 = (v8077 * v8073)
  t274 = (v8088 >> 0x3c)
  t275 = (v8097 >> 0x20)
  t276 = (v8099 >> (zext<64>(extract<7:0>(v8090)) & 0x3f))
  t277 = (v8113 ^ v8066)
  t278 = (v8115 | v8008)
  t279 = (v8106 ^ v8084)
  t280 = (v8129 * v8073)
  t281 = (v8136 ^ v7944)
  t282 = (v8147 ^ v8140)
  t283 = (v8182 + v7466)
  t284 = (v8192 - v8184)
  t285 = (v8149 | v8122)
  t286 = concat(0x0, ((v8231 == 1) ? 0x1 : 0x0))
  t287 = (v8237 ^ v8235)
  t288 = (v8239 * v8235)
  t289 = (v8250 >> 0x3c)
  t290 = (v8246 >> 0x20)
  t291 = (v8261 >> (zext<64>(extract<7:0>(v8254)) & 0x3f))
  t292 = (v8268 ^ v8252)
  t293 = (v8275 * v8235)
  t294 = (v8282 ^ v7944)
  t295 = (v8304 - v7466)
  t296 = (v8306 - v7585)
  t297 = (v8338 + v8330)
  t298 = (v8184 + v6333)
  t299 = (v8364 + v8356)
  t300 = (v8419 - v8421)
  t301 = (v8458 | v7404)
  t302 = (v8467 | v8460)
  t303 = (v8423 * v8478)
  t304 = (v8485 + v8421)
  t305 = zext<?>(v8565)
  t306 = (v8688 - v8681)
  t307 = (v8690 + v8698)
  t308 = (v8708 | v8449)
  t309 = (v8717 * v8700)
  t310 = (v8681 + v8724)
  t311 = (v8736 - v8728)
  t312 = (v8738 + v8698)
  t313 = (v8758 - v8724)
  t314 = (v8782 + v8774)
  t315 = (v8815 * v8817)
  t316 = (v8825 * v8817)
  t317 = (v8832 * v8478)
  t318 = (v8836 + v8819)
  t319 = (v8859 * v8861)
  t320 = (v8867 * v8863)
  t321 = (v8869 + v5685)
  t322 = (v8881 * v8861)
  t323 = (v8887 * v8863)
  t324 = (v8889 + v8883)
  t325 = (v8908 + v8873)
  t326 = (v8478 * v6254)
  t327 = (v8931 + v8819)
  t328 = (v9012 * v9014)
  t329 = (v9022 * v9020)
  t330 = (v9047 * v9014)
  t331 = (v9053 * v9014)
  t332 = (v9014 & 0xffffffffffffff00)
  t333 = (v9071 | v9064)
  t334 = (v9080 * v9073)
  t335 = (v9082 + v9024)
  t336 = (v9086 * v8460)
  t337 = (v9016 + v9103)
  t338 = (v9049 - v9103)
  t339 = (v9060 - v9103)
  t340 = (v9107 + v9131)
  t341 = (v9123 - v9131)
  t342 = concat(0x455e76f1e04d4d, ((v7277 == 1) ? 0x1 : 0x0))
  t343 = concat(0x455e76f1e04d4d, (((v7277 == 1) ? 0x1 : 0x0) & ((v7203 == 1) ? 0x1 : 0x0)))
  t344 = concat(0x455e76f1e04d4d, ((((v7277 == 1) ? 0x1 : 0x0) & ((v7203 == 1) ? 0x1 : 0x0)) & ((v7129 == 1) ? 0x1 : 0x0)))
  t345 = zext<?>(v9231)
  t346 = zext<?>(v9236)
  t347 = zext<?>(v9312)
  t348 = (v9334 * v9198)
  t349 = extract<127:64>((zext<?>(v9334) * 0x22d546c18b325f1e))
  t350 = (v9336 + v5836)
  t351 = ((v9345 + v5855) + zext<?>(v9355))
  t352 = (v9391 - v9393)
  t353 = (v9403 + v9393)
  t354 = (v9415 - v9407)
  t355 = (v9425 + v9417)
  t356 = (v9427 * v7404)
  t357 = (v9439 - v9407)
  t358 = (v9441 - v9435)
  t359 = (v9459 + v9457)
  t360 = (v9407 + v6333)
  t361 = (v9469 + v9435)
  t362 = (v9485 + v9477)
  t363 = (v9520 * v6161)
  t364 = (v9522 + v9526)
  t365 = (v9528 * v8460)
  t366 = (v9522 - v9530)
  t367 = (v9542 + v9534)
  t368 = (v9534 - v9552)
  t369 = (v9564 + v9556)
  t370 = (v9578 + v9526)
  t371 = (v9530 + v6279)
  t372 = (v9598 + v9552)
  t373 = (v9622 + v8398)
  t374 = (v9638 + v9630)
  t375 = zext<?>(v9732)
  t376 = extract<63:56>(v2059)
  t377 = extract<55:48>(v2059)
  t378 = extract<47:40>(v2059)
  t379 = extract<39:32>(v2059)
  t380 = extract<31:24>(v2059)
  t381 = extract<23:16>(v2059)
  t382 = extract<15:8>(v2059)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2056)
  t391 = extract<55:48>(v2056)
  t392 = extract<47:40>(v2056)
  t393 = extract<39:32>(v2056)
  t394 = extract<31:24>(v2056)
  t395 = extract<23:16>(v2056)
  t396 = extract<15:8>(v2056)
  t397 = extract<63:56>(v2048)
  t398 = extract<55:48>(v2048)
  t399 = extract<47:40>(v2048)
  t400 = extract<39:32>(v2048)
  t401 = extract<31:24>(v2048)
  t402 = extract<23:16>(v2048)
  t403 = extract<15:8>(v2048)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<63:56>(v2055)
  t412 = extract<55:48>(v2055)
  t413 = extract<47:40>(v2055)
  t414 = extract<39:32>(v2055)
  t415 = extract<31:24>(v2055)
  t416 = extract<23:16>(v2055)
  t417 = extract<15:8>(v2055)
  t418 = extract<63:56>(v2054)
  t419 = extract<55:48>(v2054)
  t420 = extract<47:40>(v2054)
  t421 = extract<39:32>(v2054)
  t422 = extract<31:24>(v2054)
  t423 = extract<23:16>(v2054)
  t424 = extract<15:8>(v2054)
  t425 = extract<63:56>(v2051)
  t426 = extract<55:48>(v2051)
  t427 = extract<47:40>(v2051)
  t428 = extract<39:32>(v2051)
  t429 = extract<31:24>(v2051)
  t430 = extract<23:16>(v2051)
  t431 = extract<15:8>(v2051)
  t432 = extract<63:56>(v2247)
  t433 = extract<55:48>(v2247)
  t434 = extract<47:40>(v2247)
  t435 = extract<39:32>(v2247)
  t436 = extract<31:24>(v2247)
  t437 = extract<23:16>(v2247)
  t438 = extract<15:8>(v2247)
  t439 = extract<63:56>(v2058)
  t440 = extract<55:48>(v2058)
  t441 = extract<47:40>(v2058)
  t442 = extract<39:32>(v2058)
  t443 = extract<31:24>(v2058)
  t444 = extract<23:16>(v2058)
  t445 = extract<15:8>(v2058)
  t446 = extract<63:56>(v2053)
  t447 = extract<55:48>(v2053)
  t448 = extract<47:40>(v2053)
  t449 = extract<39:32>(v2053)
  t450 = extract<31:24>(v2053)
  t451 = extract<23:16>(v2053)
  t452 = extract<15:8>(v2053)
  t453 = extract<63:56>(v2057)
  t454 = extract<55:48>(v2057)
  t455 = extract<47:40>(v2057)
  t456 = extract<39:32>(v2057)
  t457 = extract<31:24>(v2057)
  t458 = extract<23:16>(v2057)
  t459 = extract<15:8>(v2057)
  t460 = extract<63:56>(v3007)
  t461 = extract<55:48>(v3007)
  t462 = extract<47:40>(v3007)
  t463 = extract<39:32>(v3007)
  t464 = extract<31:24>(v3007)
  t465 = extract<23:16>(v3007)
  t466 = extract<15:8>(v3007)
  t467 = extract<63:56>(v4054)
  t468 = extract<55:48>(v4054)
  t469 = extract<47:40>(v4054)
  t470 = extract<39:32>(v4054)
  t471 = extract<31:24>(v4054)
  t472 = extract<23:16>(v4054)
  t473 = extract<15:8>(v4054)
  t474 = extract<63:56>(v4094)
  t475 = extract<55:48>(v4094)
  t476 = extract<47:40>(v4094)
  t477 = extract<39:32>(v4094)
  t478 = extract<31:24>(v4094)
  t479 = extract<23:16>(v4094)
  t480 = extract<15:8>(v4094)
  t481 = extract<63:56>(v4246)
  t482 = extract<55:48>(v4246)
  t483 = extract<47:40>(v4246)
  t484 = extract<39:32>(v4246)
  t485 = extract<31:24>(v4246)
  t486 = extract<23:16>(v4246)
  t487 = extract<15:8>(v4246)
  t488 = (((v4168 == 1) ? 0x1 : 0x0) & 0x1)
  t489 = zext<?>(v4304)
  t490 = (extract<31:0>(v4264) & v4305)
  t491 = extract<63:56>(v4309)
  t492 = extract<55:48>(v4309)
  t493 = extract<47:40>(v4309)
  t494 = extract<39:32>(v4309)
  t495 = extract<31:24>(v4308)
  t496 = extract<23:16>(v4308)
  t497 = extract<15:8>(v4308)
  t498 = extract<63:56>(v4696)
  t499 = extract<55:48>(v4696)
  t500 = extract<47:40>(v4696)
  t501 = extract<39:32>(v4696)
  t502 = extract<31:24>(v4696)
  t503 = extract<23:16>(v4696)
  t504 = extract<15:8>(v4696)
  t505 = extract<63:56>(v4945)
  t506 = extract<55:48>(v4945)
  t507 = extract<47:40>(v4945)
  t508 = extract<39:32>(v4945)
  t509 = extract<31:24>(v4945)
  t510 = extract<23:16>(v4945)
  t511 = extract<15:8>(v4945)
  t512 = extract<63:56>(v4928)
  t513 = extract<55:48>(v4928)
  t514 = extract<47:40>(v4928)
  t515 = extract<39:32>(v4928)
  t516 = extract<31:24>(v4928)
  t517 = extract<23:16>(v4928)
  t518 = extract<15:8>(v4928)
  t519 = (((v5007 == 0) ? 0x1 : 0x0) & 0xee)
  t520 = zext<?>(v5052)
  t521 = (0x1 & v5053)
  t522 = extract<63:56>(v5094)
  t523 = extract<55:48>(v5094)
  t524 = extract<47:40>(v5094)
  t525 = extract<39:32>(v5094)
  t526 = extract<31:24>(v5094)
  t527 = extract<23:16>(v5094)
  t528 = extract<15:8>(v5094)
  t529 = extract<63:56>(v5344)
  t530 = extract<55:48>(v5344)
  t531 = extract<47:40>(v5344)
  t532 = extract<39:32>(v5344)
  t533 = extract<31:24>(v5344)
  t534 = extract<23:16>(v5344)
  t535 = extract<15:8>(v5344)
  t536 = extract<63:56>(v5643)
  t537 = extract<55:48>(v5643)
  t538 = extract<47:40>(v5643)
  t539 = extract<39:32>(v5643)
  t540 = extract<31:24>(v5643)
  t541 = extract<23:16>(v5643)
  t542 = extract<15:8>(v5643)
  t543 = extract<63:56>(v5670)
  t544 = extract<55:48>(v5670)
  t545 = extract<47:40>(v5670)
  t546 = extract<39:32>(v5670)
  t547 = extract<31:24>(v5670)
  t548 = extract<23:16>(v5670)
  t549 = extract<15:8>(v5670)
  t550 = extract<63:56>(v5685)
  t551 = extract<55:48>(v5685)
  t552 = extract<47:40>(v5685)
  t553 = extract<39:32>(v5685)
  t554 = extract<31:24>(v5685)
  t555 = extract<23:16>(v5685)
  t556 = extract<15:8>(v5685)
  t557 = (v5713 - v5704)
  t558 = extract<31:0>(v5720)
  t559 = (v5735 + zext<?>(v5729))
  t560 = extract<63:56>(v5876)
  t561 = extract<55:48>(v5876)
  t562 = extract<47:40>(v5876)
  t563 = extract<39:32>(v5876)
  t564 = extract<31:24>(v5876)
  t565 = extract<23:16>(v5876)
  t566 = extract<15:8>(v5876)
  t567 = (v6139 - v6146)
  t568 = (extract<31:0>(v6158) & extract<31:0>(v6088))
  t569 = extract<63:56>(v6161)
  t570 = extract<55:48>(v6161)
  t571 = extract<47:40>(v6161)
  t572 = extract<39:32>(v6161)
  t573 = extract<31:24>(v6160)
  t574 = extract<23:16>(v6160)
  t575 = extract<15:8>(v6160)
  t576 = extract<63:56>(v6217)
  t577 = extract<55:48>(v6217)
  t578 = extract<47:40>(v6217)
  t579 = extract<39:32>(v6217)
  t580 = extract<31:24>(v6217)
  t581 = extract<23:16>(v6217)
  t582 = extract<15:8>(v6217)
  t583 = extract<63:56>(v6235)
  t584 = extract<55:48>(v6235)
  t585 = extract<47:40>(v6235)
  t586 = extract<39:32>(v6235)
  t587 = extract<31:24>(v6235)
  t588 = extract<23:16>(v6235)
  t589 = extract<15:8>(v6235)
  t590 = extract<63:56>(v6254)
  t591 = extract<55:48>(v6254)
  t592 = extract<47:40>(v6254)
  t593 = extract<39:32>(v6254)
  t594 = extract<31:24>(v6254)
  t595 = extract<23:16>(v6254)
  t596 = extract<15:8>(v6254)
  t597 = extract<63:56>(v6279)
  t598 = extract<55:48>(v6279)
  t599 = extract<47:40>(v6279)
  t600 = extract<39:32>(v6279)
  t601 = extract<31:24>(v6279)
  t602 = extract<23:16>(v6279)
  t603 = extract<15:8>(v6279)
  t604 = (v6306 - 0x40)
  t605 = (v6321 + zext<?>(v6315))
  t606 = extract<63:56>(v6333)
  t607 = extract<55:48>(v6333)
  t608 = extract<47:40>(v6333)
  t609 = extract<39:32>(v6333)
  t610 = extract<31:24>(v6333)
  t611 = extract<23:16>(v6333)
  t612 = extract<15:8>(v6333)
  t613 = extract<63:56>(v6346)
  t614 = extract<55:48>(v6346)
  t615 = extract<47:40>(v6346)
  t616 = extract<39:32>(v6346)
  t617 = extract<31:24>(v6346)
  t618 = extract<23:16>(v6346)
  t619 = extract<15:8>(v6346)
  t620 = extract<63:56>(v6359)
  t621 = extract<55:48>(v6359)
  t622 = extract<47:40>(v6359)
  t623 = extract<39:32>(v6359)
  t624 = extract<31:24>(v6359)
  t625 = extract<23:16>(v6359)
  t626 = extract<15:8>(v6359)
  t627 = extract<63:56>(v6372)
  t628 = extract<55:48>(v6372)
  t629 = extract<47:40>(v6372)
  t630 = extract<39:32>(v6372)
  t631 = extract<31:24>(v6372)
  t632 = extract<23:16>(v6372)
  t633 = extract<15:8>(v6372)
  t634 = extract<63:56>(v6400)
  t635 = extract<55:48>(v6400)
  t636 = extract<47:40>(v6400)
  t637 = extract<39:32>(v6400)
  t638 = extract<31:24>(v6400)
  t639 = extract<23:16>(v6400)
  t640 = extract<15:8>(v6400)
  t641 = (v6511 - 0x30)
  t642 = (extract<31:0>(v5720) + zext<?>(v6520))
  t643 = extract<63:56>(v6542)
  t644 = extract<55:48>(v6542)
  t645 = extract<47:40>(v6542)
  t646 = extract<39:32>(v6542)
  t647 = extract<31:24>(v6542)
  t648 = extract<23:16>(v6542)
  t649 = extract<15:8>(v6542)
  t650 = extract<63:56>(v6385)
  t651 = extract<55:48>(v6385)
  t652 = extract<47:40>(v6385)
  t653 = extract<39:32>(v6385)
  t654 = extract<31:24>(v6385)
  t655 = extract<23:16>(v6385)
  t656 = extract<15:8>(v6385)
  t657 = (v6562 - 0x18)
  t658 = (extract<31:0>(v6600) + zext<?>(v6609))
  t659 = extract<63:56>(v6938)
  t660 = extract<55:48>(v6938)
  t661 = extract<47:40>(v6938)
  t662 = extract<39:32>(v6938)
  t663 = extract<31:24>(v6938)
  t664 = extract<23:16>(v6938)
  t665 = extract<15:8>(v6938)
  t666 = (v7114 - v7121)
  t667 = ((v7129 == 1) ? 0x1 : 0x0)
  t668 = (v7188 - v7195)
  t669 = ((v7203 == 1) ? 0x1 : 0x0)
  t670 = (v7262 - v7269)
  t671 = ((v7277 == 1) ? 0x1 : 0x0)
  t672 = extract<63:56>(v7336)
  t673 = extract<55:48>(v7336)
  t674 = extract<47:40>(v7336)
  t675 = extract<39:32>(v7336)
  t676 = extract<31:24>(v7336)
  t677 = extract<23:16>(v7336)
  t678 = extract<15:8>(v7336)
  t679 = extract<31:0>(v7205)
  t680 = ((((v7203 == 1) ? 0x1 : 0x0) & ((v7129 == 1) ? 0x1 : 0x0)) & ((v7277 == 1) ? 0x1 : 0x0))
  t681 = zext<?>(v7399)
  t682 = (v7400 & 0x1)
  t683 = extract<63:56>(v7404)
  t684 = extract<55:48>(v7404)
  t685 = extract<47:40>(v7404)
  t686 = extract<39:32>(v7404)
  t687 = extract<31:24>(v7403)
  t688 = extract<23:16>(v7403)
  t689 = extract<15:8>(v7403)
  t690 = extract<63:56>(v8286)
  t691 = extract<55:48>(v8286)
  t692 = extract<47:40>(v8286)
  t693 = extract<39:32>(v8286)
  t694 = extract<31:24>(v8286)
  t695 = extract<23:16>(v8286)
  t696 = extract<15:8>(v8286)
  t697 = extract<63:56>(v8398)
  t698 = extract<55:48>(v8398)
  t699 = extract<47:40>(v8398)
  t700 = extract<39:32>(v8398)
  t701 = extract<31:24>(v8398)
  t702 = extract<23:16>(v8398)
  t703 = extract<15:8>(v8398)
  t704 = extract<63:56>(v8406)
  t705 = extract<55:48>(v8406)
  t706 = extract<47:40>(v8406)
  t707 = extract<39:32>(v8406)
  t708 = extract<31:24>(v8406)
  t709 = extract<23:16>(v8406)
  t710 = extract<15:8>(v8406)
  t711 = extract<63:56>(v8489)
  t712 = extract<55:48>(v8489)
  t713 = extract<47:40>(v8489)
  t714 = extract<39:32>(v8489)
  t715 = extract<31:24>(v8489)
  t716 = extract<23:16>(v8489)
  t717 = extract<15:8>(v8489)
  t718 = (v6160 | extract<31:0>(v8460))
  t719 = extract<63:56>(v8796)
  t720 = extract<55:48>(v8796)
  t721 = extract<47:40>(v8796)
  t722 = extract<39:32>(v8796)
  t723 = extract<31:24>(v8796)
  t724 = extract<23:16>(v8796)
  t725 = extract<15:8>(v8796)
  t726 = extract<63:56>(v8840)
  t727 = extract<55:48>(v8840)
  t728 = extract<47:40>(v8840)
  t729 = extract<39:32>(v8840)
  t730 = extract<31:24>(v8840)
  t731 = extract<23:16>(v8840)
  t732 = extract<15:8>(v8840)
  t733 = extract<63:56>(v8912)
  t734 = extract<55:48>(v8912)
  t735 = extract<47:40>(v8912)
  t736 = extract<39:32>(v8912)
  t737 = extract<31:24>(v8912)
  t738 = extract<23:16>(v8912)
  t739 = extract<15:8>(v8912)
  t740 = extract<63:56>(v8935)
  t741 = extract<55:48>(v8935)
  t742 = extract<47:40>(v8935)
  t743 = extract<39:32>(v8935)
  t744 = extract<31:24>(v8935)
  t745 = extract<23:16>(v8935)
  t746 = extract<15:8>(v8935)
  t747 = extract<63:56>(v9155)
  t748 = extract<55:48>(v9155)
  t749 = extract<47:40>(v9155)
  t750 = extract<39:32>(v9155)
  t751 = extract<31:24>(v9155)
  t752 = extract<23:16>(v9155)
  t753 = extract<15:8>(v9155)
  t754 = ((((v7277 == 1) ? 0x1 : 0x0) & ((v7203 == 1) ? 0x1 : 0x0)) & ((v7129 == 1) ? 0x1 : 0x0))
  t755 = zext<?>(v9230)
  t756 = (v9231 & 0x1)
  t757 = (v9236 | 0x1)
  t758 = extract<63:56>(v9353)
  t759 = extract<55:48>(v9353)
  t760 = extract<47:40>(v9353)
  t761 = extract<39:32>(v9353)
  t762 = extract<31:24>(v9353)
  t763 = extract<23:16>(v9353)
  t764 = extract<15:8>(v9353)
  t765 = extract<63:56>(v9361)
  t766 = extract<55:48>(v9361)
  t767 = extract<47:40>(v9361)
  t768 = extract<39:32>(v9361)
  t769 = extract<31:24>(v9361)
  t770 = extract<23:16>(v9361)
  t771 = extract<15:8>(v9361)
  t772 = extract<63:56>(v9501)
  t773 = extract<55:48>(v9501)
  t774 = extract<47:40>(v9501)
  t775 = extract<39:32>(v9501)
  t776 = extract<31:24>(v9501)
  t777 = extract<23:16>(v9501)
  t778 = extract<15:8>(v9501)
  t779 = concat(v9381, v9382, v9383, v9384, v9385, v9386, v9387, v9388, v9370, v9371, v9372, v9373, v9374, v9375, v9376, v9377)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b29e3f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b8d1e9: mov rbp, rsp
    rbp = v2770;

    // 0x180b8d1f3: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x180b8d1f8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180b8d200: mov rax, r12
    rax = v2673;

    // 0x180b8d207: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180b8d20f: mov r13, qword ptr [rax + 0x198]
    r13 = v2731;

    // 0x180b8d275: sub rdi, rcx
    rdi = t1;

    // 0x180b8d278: sub rdi, r9
    rdi = t2;

    // 0x180b8d285: add r8, rdi
    r8 = t3;

    // 0x180b8d288: imul r8, rsi
    r8 = v2908;

    // 0x180b8d29f: mov r11, rdi
    r11 = v2937;

    // 0x180b8d2b2: sub rsi, r8
    rsi = t4;

    // 0x180b8d2bf: add rdi, rsi
    rdi = t5;

    // 0x180b8d2ca: add r9, rcx
    r9 = t6;

    // 0x180b8d2cd: add r9, r8
    r9 = t7;

    // 0x180b8d2d0: add r9, rdi
    r9 = v2999;

    // 0x180b8d2e4: mov rsi, rbx
    rsi = v2792;

    // 0x180b8d2e7: sub rsi, rcx
    rsi = t8;

    // 0x180b8d2f4: add rdi, rsi
    rdi = t9;

    // 0x180b8d308: add rsi, rdi
    rsi = v3061;

    // 0x180b8d319: mov r8, r12
    r8 = v2809;

    // 0x180b8d31c: xor r8, rsi
    r8 = v3088;

    // 0x180b8d323: mov rcx, r8
    rcx = v3099;

    // 0x180b8d32a: mov rdi, r8
    rdi = v3099;

    // 0x180b8d33e: mov r11, r12
    r11 = v2809;

    // 0x180b8d341: xor r11, r9
    r11 = v3128;

    // 0x180b8d348: mov rcx, r11
    rcx = v3139;

    // 0x180b8d34f: mov r14, r11
    r14 = v3139;

    // 0x180b8d381: mov r9, r12
    r9 = v2809;

    // 0x180b8d384: xor r9, r8
    r9 = v3207;

    // 0x180b8d38b: mov rcx, r9
    rcx = v3218;

    // 0x180b8d392: mov r11, r9
    r11 = v3218;

    // 0x180b8d3bd: mov r11, r12
    r11 = v2809;

    // 0x180b8d3c0: xor r11, r8
    r11 = v3274;

    // 0x180b8d3c7: mov rcx, r11
    rcx = v3285;

    // 0x180b8d3ce: mov r14, r11
    r14 = v3285;

    // 0x180b8d403: mov r11, r12
    r11 = v2809;

    // 0x180b8d406: xor r11, r9
    r11 = v3357;

    // 0x180b8d40d: mov rcx, r11
    rcx = v3368;

    // 0x180b8d414: mov r14, r11
    r14 = v3368;

    // 0x180b8d43b: mov r14, rdi
    r14 = v3432;

    // 0x180b8d448: mov r11, r12
    r11 = v2809;

    // 0x180b8d44b: xor r11, r9
    r11 = v3436;

    // 0x180b8d452: mov rcx, r11
    rcx = v3447;

    // 0x180b8d459: mov rdi, r11
    rdi = v3447;

    // 0x180b8d466: mov r15, r14
    r15 = v3476;

    // 0x180b8d47e: mov r11, r12
    r11 = v2809;

    // 0x180b8d481: xor r11, r9
    r11 = v3507;

    // 0x180b8d488: mov rcx, r11
    rcx = v3518;

    // 0x180b8d48f: mov r8, r11
    r8 = v3518;

    // 0x180b8d4ad: mov r11, r12
    r11 = v2809;

    // 0x180b8d4b0: xor r11, r9
    r11 = v3565;

    // 0x180b8d4b7: mov rcx, r11
    rcx = v3576;

    // 0x180b8d4be: mov r14, r11
    r14 = v3576;

    // 0x180b8d507: sub r8, rsi
    r8 = v3665;

    // 0x180b8d50a: imul r8, r11
    r8 = v3667;

    // 0x180b8d51f: mov r14, r12
    r14 = v2809;

    // 0x180b8d522: xor r14, r11
    r14 = v3688;

    // 0x180b8d529: mov rcx, r14
    rcx = v3699;

    // 0x180b8d530: mov r15, r14
    r15 = v3699;

    // 0x180b8d55b: mov r14, r9
    r14 = v3770;

    // 0x180b8d56b: mov r11, r12
    r11 = v2809;

    // 0x180b8d56e: xor r11, r9
    r11 = v3776;

    // 0x180b8d575: mov rcx, r11
    rcx = v3787;

    // 0x180b8d57c: mov r15, r11
    r15 = v3787;

    // 0x180b8d59e: add r8, rsi
    r8 = v3675;

    // 0x180b8d5a1: mov rax, r15
    rax = v3845;

    // 0x180b8d5b8: add r15, r8
    r15 = v3863;

    // 0x180b8d5c5: mov rdi, rbx
    rdi = v2792;

    // 0x180b8d5c8: xor rdi, rsi
    rdi = t10;

    // 0x180b8d5cb: imul rdi, rsi
    rdi = t11;

    // 0x180b8d5cf: mov rcx, rdi
    rcx = v3914;

    // 0x180b8d5d2: shr rcx, 0x3c
    rcx = t12;

    // 0x180b8d5d6: mov rax, rdi
    rax = v3914;

    // 0x180b8d5d9: shr rax, 0x20
    rax = t13;

    // 0x180b8d5dd: shr rax, cl
    rax = t14;

    // 0x180b8d5e0: xor rax, rdi
    rax = t15;

    // 0x180b8d5ed: mov r9, rbx
    r9 = v2792;

    // 0x180b8d5f0: xor r9, r8
    r9 = t16;

    // 0x180b8d5f3: imul r9, r8
    r9 = t17;

    // 0x180b8d5f7: mov rcx, r9
    rcx = v3961;

    // 0x180b8d5fa: shr rcx, 0x3c
    rcx = t18;

    // 0x180b8d5fe: mov rdi, r9
    rdi = v3961;

    // 0x180b8d601: shr rdi, 0x20
    rdi = t19;

    // 0x180b8d605: shr rdi, cl
    rdi = t20;

    // 0x180b8d608: imul rax, rsi
    rax = t21;

    // 0x180b8d60c: xor rdi, r9
    rdi = t22;

    // 0x180b8d60f: imul rdi, r8
    rdi = t23;

    // 0x180b8d613: xor rdi, rax
    rdi = t24;

    // 0x180b8d620: mov r8, rbx
    r8 = v2792;

    // 0x180b8d623: xor r8, rsi
    r8 = t25;

    // 0x180b8d626: imul r8, rsi
    r8 = t26;

    // 0x180b8d62a: mov rcx, r8
    rcx = v4023;

    // 0x180b8d62d: shr rcx, 0x3c
    rcx = t27;

    // 0x180b8d631: mov r9, r8
    r9 = v4023;

    // 0x180b8d634: shr r9, 0x20
    r9 = t28;

    // 0x180b8d638: shr r9, cl
    r9 = t29;

    // 0x180b8d645: xor rcx, rdi
    rcx = t30;

    // 0x180b8d648: mov rdi, rcx
    rdi = v4054;

    // 0x180b8d64f: xor r9, r8
    r9 = t31;

    // 0x180b8d652: imul r9, rsi
    r9 = t32;

    // 0x180b8d656: xor r9, rax
    r9 = t33;

    // 0x180b8d663: xor rsi, r9
    rsi = t34;

    // 0x180b8d66a: mov r11, r13
    r11 = v2811;

    // 0x180b8d68d: imul r13, rcx
    r13 = v4136;

    // 0x180b8d691: mov rcx, rdi
    rcx = v4061;

    // 0x180b8d694: or rcx, rsi
    rcx = t35;

    // 0x180b8d697: sete sil
    rsi = t36;

    // 0x180b8d6a5: mov r8, rbx
    r8 = v2792;

    // 0x180b8d6a8: xor r8, rdi
    r8 = t37;

    // 0x180b8d6ab: imul r8, rdi
    r8 = t38;

    // 0x180b8d6af: mov rcx, r8
    rcx = v4183;

    // 0x180b8d6b2: shr rcx, 0x3c
    rcx = t39;

    // 0x180b8d6b6: mov r9, r8
    r9 = v4183;

    // 0x180b8d6b9: shr r9, 0x20
    r9 = t40;

    // 0x180b8d6bd: shr r9, cl
    r9 = t41;

    // 0x180b8d6c0: xor r9, r8
    r9 = t42;

    // 0x180b8d6c3: imul r9, rdi
    r9 = t43;

    // 0x180b8d6c7: and sil, dl
    rsi = t44;

    // 0x180b8d6ca: xor r9, rax
    r9 = t45;

    // 0x180b8d6da: xor rdx, r9
    rdx = t46;

    // 0x180b8d6e1: sete r10b
    r10 = t47;

    // 0x180b8d6ef: xor rbx, rdi
    rbx = t48;

    // 0x180b8d6f2: imul rbx, rdi
    rbx = t49;

    // 0x180b8d6f6: mov rcx, rbx
    rcx = v4275;

    // 0x180b8d6f9: shr rcx, 0x3c
    rcx = t50;

    // 0x180b8d6fd: mov rdx, rbx
    rdx = v4275;

    // 0x180b8d700: shr rdx, 0x20
    rdx = t51;

    // 0x180b8d704: shr rdx, cl
    rdx = t52;

    // 0x180b8d707: movzx ecx, sil
    rcx = t53;

    // 0x180b8d70b: and r10d, ecx
    r10 = t54;

    // 0x180b8d715: xor rdx, rbx
    rdx = t55;

    // 0x180b8d718: imul rdx, rdi
    rdx = t56;

    // 0x180b8d71c: xor rdx, rax
    rdx = t57;

    // 0x180b8d71f: sub rdx, r15
    rdx = t58;

    // 0x180b8d722: sub rdx, r13
    rdx = t59;

    // 0x180b8d72f: mov r8, r12
    r8 = v2809;

    // 0x180b8d732: xor r8, rsi
    r8 = v4361;

    // 0x180b8d739: mov rcx, r8
    rcx = v4372;

    // 0x180b8d740: mov rax, r8
    rax = v4372;

    // 0x180b8d747: shr rax, cl
    rax = v4387;

    // 0x180b8d754: add rdi, rdx
    rdi = t60;

    // 0x180b8d768: mov rsi, r12
    rsi = v2809;

    // 0x180b8d76b: xor rsi, rdx
    rsi = v4422;

    // 0x180b8d772: mov rcx, rsi
    rcx = v4433;

    // 0x180b8d779: mov r8, rsi
    r8 = v4433;

    // 0x180b8d7a4: mov r8, r12
    r8 = v2809;

    // 0x180b8d7a7: xor r8, rdx
    r8 = v4489;

    // 0x180b8d7ae: mov rcx, r8
    rcx = v4500;

    // 0x180b8d7b5: mov r9, r8
    r9 = v4500;

    // 0x180b8d7d6: imul rdi, r10
    rdi = t61;

    // 0x180b8d7dd: mov r14, qword ptr [rbp - 0x10]
    r14 = v2939;

    // 0x180b8d7e4: lea rdx, [rdi + r13]
    rdx = t62;

    // 0x180b8d7e8: add rdx, r15
    rdx = t63;

    // 0x180b8d7f5: sub r8, rdx
    r8 = t64;

    // 0x180b8d818: mov r9, r12
    r9 = v2809;

    // 0x180b8d81b: xor r9, rcx
    r9 = v4628;

    // 0x180b8d822: mov rcx, r9
    rcx = v4639;

    // 0x180b8d829: mov r8, r9
    r8 = v4639;

    // 0x180b8d830: shr r8, cl
    r8 = v4654;

    // 0x180b8d833: mov r10, qword ptr [rbp - 0x28]
    r10 = v2673;

    // 0x180b8d837: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x180b8d83e: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2398;

    // 0x180b8d849: mov rcx, qword ptr [r10 + 0x178]
    rcx = v2057;

    // 0x180b8d854: mov r11, qword ptr [r10 + 0x50]
    r11 = v2234;

    // 0x180b8d862: mov r10, qword ptr [rbp - 0x20]
    r10 = v3007;

    // 0x180b8d866: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3069;

    // 0x180b8d8a3: xor r12, r8
    r12 = v4774;

    // 0x180b8d8aa: mov rcx, r12
    rcx = v4783;

    // 0x180b8d8b1: mov r14, r12
    r14 = v4783;

    // 0x180b8d8cb: mov rax, r14
    rax = v4832;

    // 0x180b8d8d4: sub rax, rdi
    rax = t65;

    // 0x180b8d8d7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4604;

    // 0x180b8d8db: sub rax, rdi
    rax = v4857;

    // 0x180b8d8e8: add rcx, rax
    rcx = t66;

    // 0x180b8d8eb: mov r12, qword ptr [rbp - 0x48]
    r12 = v4670;

    // 0x180b8d8ef: add rdx, r12
    rdx = t67;

    // 0x180b8d8f2: add rdx, rdi
    rdx = v4887;

    // 0x180b8d8ff: add rdi, rdx
    rdi = t68;

    // 0x180b8d90a: add rdi, rcx
    rdi = v4905;

    // 0x180b8d90d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4246;

    // 0x180b8d911: or rdx, qword ptr [rbp - 0x78]
    rdx = t69;

    // 0x180b8d915: add r11, rdi
    r11 = t70;

    // 0x180b8d91c: mov r9, qword ptr [rbp - 0x58]
    r9 = v2811;

    // 0x180b8d926: or r10, qword ptr [rbp - 0x30]
    r10 = v4591;

    // 0x180b8d92a: mov al, byte ptr [rbp - 1]
    rax = t71;

    // 0x180b8d92f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3816;

    // 0x180b8d933: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3647;

    // 0x180b8d93a: or rcx, rsi
    rcx = v4993;

    // 0x180b8d93d: or rdx, qword ptr [rbp - 0x80]
    rdx = t72;

    // 0x180b8d941: mov r15, qword ptr [rbp - 0x28]
    r15 = v2673;

    // 0x180b8d948: setne dl
    rdx = t73;

    // 0x180b8d94b: or dl, al
    rdx = t73;

    // 0x180b8d94d: and dl, bl
    rdx = t74;

    // 0x180b8d968: lea r8, [rdi + rax]
    r8 = v5044;

    // 0x180b8d96c: imul r8, rcx
    r8 = v5046;

    // 0x180b8d970: movzx edx, dl
    rdx = t75;

    // 0x180b8d973: and ecx, edx
    rcx = t76;

    // 0x180b8d979: or rcx, r10
    rcx = v5057;

    // 0x180b8d986: mov rax, qword ptr [rbp - 0x68]
    rax = v4683;

    // 0x180b8d98e: imul rdx, rcx
    rdx = t77;

    // 0x180b8d992: add rdx, rax
    rdx = t78;

    // 0x180b8d99c: mov rax, r9
    rax = v4964;

    // 0x180b8d9a3: mov r9, qword ptr [rbp - 0x70]
    r9 = v4696;

    // 0x180b8d9a7: mov rcx, r9
    rcx = v5130;

    // 0x180b8d9aa: and rcx, 0xffffffffffffff00
    rcx = t79;

    // 0x180b8d9b4: or rdx, rcx
    rdx = t80;

    // 0x180b8d9c5: imul r13, rdx
    r13 = t81;

    // 0x180b8d9c9: mov rcx, r9
    rcx = v5130;

    // 0x180b8d9cc: sub r13, r9
    r13 = t82;

    // 0x180b8d9cf: mov rax, rsi
    rax = v4993;

    // 0x180b8d9d2: imul r13, rsi
    r13 = v5160;

    // 0x180b8d9e0: mov rbx, r12
    rbx = v4885;

    // 0x180b8d9e7: imul rsi, rax
    rsi = v5178;

    // 0x180b8da0f: imul r15, rcx
    r15 = t83;

    // 0x180b8da1d: imul r12, rcx
    r12 = t84;

    // 0x180b8da21: add rcx, r13
    rcx = t85;

    // 0x180b8da24: sub r15, r13
    r15 = t86;

    // 0x180b8da27: mov rax, qword ptr [rbp - 0x38]
    rax = v3816;

    // 0x180b8da33: add r13, rax
    r13 = v5170;

    // 0x180b8da36: sub r12, r13
    r12 = t87;

    // 0x180b8da39: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4144;

    // 0x180b8da40: imul r12, rdx
    r12 = v5264;

    // 0x180b8da44: add rax, r12
    rax = v5274;

    // 0x180b8da47: add r12, r13
    r12 = t88;

    // 0x180b8da4a: add rcx, rax
    rcx = t89;

    // 0x180b8da4d: sub r15, rax
    r15 = t90;

    // 0x180b8da50: neg r12
    r12 = t91;

    // 0x180b8da53: mov r13, qword ptr [rbp - 0x88]
    r13 = v4309;

    // 0x180b8da5a: imul r12, r13
    r12 = t92;

    // 0x180b8da5e: add rcx, r12
    rcx = t93;

    // 0x180b8da61: sub r15, r12
    r15 = t94;

    // 0x180b8da68: add r15, rcx
    r15 = v5324;

    // 0x180b8da6b: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x180b8da77: sub rbx, r11
    rbx = v5194;

    // 0x180b8da87: imul rax, rdx
    rax = v5375;

    // 0x180b8da8b: mov rcx, rbx
    rcx = v5365;

    // 0x180b8daa9: sub rbx, rcx
    rbx = v5419;

    // 0x180b8dabe: add r11, rsi
    r11 = v5180;

    // 0x180b8dac4: add r11, rcx
    r11 = v5457;

    // 0x180b8dad4: add rax, r10
    rax = v5475;

    // 0x180b8daf7: imul rax, rdx
    rax = v5523;

    // 0x180b8db05: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3476;

    // 0x180b8db13: imul rcx, r13
    rcx = t95;

    // 0x180b8db17: sub rdi, rcx
    rdi = t96;

    // 0x180b8db24: add rdi, rsi
    rdi = t97;

    // 0x180b8db2c: add r8, rdx
    r8 = v5048;

    // 0x180b8db32: add r8, rcx
    r8 = t98;

    // 0x180b8db35: add r8, rdi
    r8 = v5601;

    // 0x180b8db42: add rax, r8
    rax = t99;

    // 0x180b8db45: add rax, qword ptr [rbp - 0x20]
    rax = t100;

    // 0x180b8db50: pop rbp
    rbp = v2057;

    // 0x1816f22ed: mov rbp, rsp
    rbp = v5648;

    // 0x1816f22f7: mov rax, qword ptr [r12 + 0xc0]
    rax = v5094;

    // 0x1816f2310: imul r14, rax
    r14 = t101;

    // 0x1816f2322: mov rax, r14
    rax = v5685;

    // 0x1816f2325: and rax, rsi
    rax = t102;

    // 0x1816f2328: lea rcx, [r14 + 0x50]
    rcx = t103;

    // 0x1816f232c: and rcx, rsi
    rcx = t104;

    // 0x1816f232f: shr r14, 0x28
    r14 = t105;

    // 0x1816f2336: mov edi, r14d
    rdi = t106;

    // 0x1816f2339: adc edi, 0
    rdi = t107;

    // 0x1816f233c: shl rdi, 0x28
    rdi = t108;

    // 0x1816f2340: or rdi, rcx
    rdi = t109;

    // 0x1816f2343: mov r9, qword ptr [r12 + 0x198]
    r9 = v5483;

    // 0x1816f2368: sub rax, rdi
    rax = t110;

    // 0x1816f236b: imul rax, rcx
    rax = v5795;

    // 0x1816f239d: mov r15, rcx
    r15 = v5855;

    // 0x1816f23a7: mov r13, qword ptr [r12 + 0x80]
    r13 = v2049;

    // 0x1816f23b9: mov r10, r13
    r10 = v5876;

    // 0x1816f23bc: xor r10, r8
    r10 = t111;

    // 0x1816f23bf: imul r10, r8
    r10 = t112;

    // 0x1816f23c3: mov rcx, r10
    rcx = v5889;

    // 0x1816f23c6: shr rcx, 0x3c
    rcx = t113;

    // 0x1816f23ca: mov rsi, r10
    rsi = v5889;

    // 0x1816f23cd: shr rsi, 0x20
    rsi = t114;

    // 0x1816f23d1: shr rsi, cl
    rsi = t115;

    // 0x1816f23d4: xor rsi, r10
    rsi = t116;

    // 0x1816f23d7: imul rsi, r8
    rsi = t117;

    // 0x1816f23e5: mov r10, r13
    r10 = v5876;

    // 0x1816f23e8: xor r10, r8
    r10 = t118;

    // 0x1816f23eb: imul r10, r8
    r10 = t119;

    // 0x1816f23ef: mov rcx, r10
    rcx = v5940;

    // 0x1816f23f2: shr rcx, 0x3c
    rcx = t120;

    // 0x1816f23f6: mov r11, r10
    r11 = v5940;

    // 0x1816f23f9: shr r11, 0x20
    r11 = t121;

    // 0x1816f23fd: shr r11, cl
    r11 = t122;

    // 0x1816f2400: xor r11, r10
    r11 = t123;

    // 0x1816f2403: imul r11, r8
    r11 = t124;

    // 0x1816f2407: xor r11, rsi
    r11 = t125;

    // 0x1816f2414: xor r8, r11
    r8 = t126;

    // 0x1816f2421: mov r11, r13
    r11 = v5876;

    // 0x1816f2428: xor r11, r10
    r11 = t127;

    // 0x1816f242b: imul r11, r10
    r11 = t128;

    // 0x1816f242f: mov rcx, r11
    rcx = v6018;

    // 0x1816f2432: shr rcx, 0x3c
    rcx = t129;

    // 0x1816f2436: mov rbx, r11
    rbx = v6018;

    // 0x1816f2439: shr rbx, 0x20
    rbx = t130;

    // 0x1816f243d: shr rbx, cl
    rbx = t131;

    // 0x1816f2440: xor rbx, r11
    rbx = t132;

    // 0x1816f2443: imul rbx, r10
    rbx = t133;

    // 0x1816f2447: xor rbx, rsi
    rbx = t134;

    // 0x1816f2454: xor rcx, rbx
    rcx = t135;

    // 0x1816f2459: or rcx, r8
    rcx = t136;

    // 0x1816f245c: sete bl
    rbx = t137;

    // 0x1816f2469: xor r13, r8
    r13 = t138;

    // 0x1816f246c: imul r13, r8
    r13 = t139;

    // 0x1816f2470: mov rcx, r13
    rcx = v6099;

    // 0x1816f2473: shr rcx, 0x3c
    rcx = t140;

    // 0x1816f2477: mov r11, r13
    r11 = v6099;

    // 0x1816f247a: shr r11, 0x20
    r11 = t141;

    // 0x1816f247e: shr r11, cl
    r11 = t142;

    // 0x1816f2481: xor r11, r13
    r11 = t143;

    // 0x1816f2484: imul r11, r8
    r11 = t144;

    // 0x1816f2488: xor r11, rsi
    r11 = t145;

    // 0x1816f249d: sete cl
    rcx = t146;

    // 0x1816f24a0: and ecx, ebx
    rcx = t147;

    // 0x1816f24a2: mov r8, rcx
    r8 = v6161;

    // 0x1816f24b6: mov r13, r9
    r13 = v5761;

    // 0x1816f24d7: xor r10, qword ptr [r12 + 0xf0]
    r10 = t148;

    // 0x1816f24e6: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1816f24ff: imul rcx, r10
    rcx = t149;

    // 0x1816f2503: add rcx, qword ptr [r12 + 0xc8]
    rcx = t150;

    // 0x1816f251c: imul rcx, r8
    rcx = t151;

    // 0x1816f2520: add rcx, qword ptr [r12 + 0x50]
    rcx = t152;

    // 0x1816f2530: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5685;

    // 0x1816f2534: lea rcx, [rbx + 0x40]
    rcx = t153;

    // 0x1816f2542: and rcx, r10
    rcx = t154;

    // 0x1816f2549: mov r8d, r14d
    r8 = t155;

    // 0x1816f254c: adc r8d, 0
    r8 = t156;

    // 0x1816f2550: mov r11, qword ptr [r12]
    r11 = v4928;

    // 0x1816f255b: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1816f2564: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1816f256d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1816f2579: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1816f2581: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1816f2590: mov rdx, qword ptr [r12 + 0x178]
    rdx = v5344;

    // 0x1816f25c2: shl r8, 0x28
    r8 = t157;

    // 0x1816f25c6: or r8, rcx
    r8 = t158;

    // 0x1816f25d0: mov rcx, rax
    rcx = v6472;

    // 0x1816f25d3: sub rcx, r8
    rcx = t159;

    // 0x1816f25d6: mov r15, qword ptr [rbp - 0x70]
    r15 = v5780;

    // 0x1816f25da: imul rcx, r15
    rcx = v6476;

    // 0x1816f25e4: lea rcx, [rbx + 0x30]
    rcx = t160;

    // 0x1816f25e8: and rcx, r10
    rcx = t161;

    // 0x1816f25ef: adc r14d, 0
    r14 = t162;

    // 0x1816f25f3: shl r14, 0x28
    r14 = t163;

    // 0x1816f25f7: or r14, rcx
    r14 = t164;

    // 0x1816f25fe: lea rcx, [r9 + 0x18]
    rcx = t165;

    // 0x1816f2602: and rcx, r10
    rcx = t166;

    // 0x1816f2605: mov r10, rax
    r10 = v6472;

    // 0x1816f2608: mov rdi, rax
    rdi = v6472;

    // 0x1816f260b: sub rdi, r14
    rdi = t167;

    // 0x1816f260e: imul rdi, r15
    rdi = v6573;

    // 0x1816f2612: mov rdx, r9
    rdx = v6385;

    // 0x1816f2615: mov rax, r9
    rax = v6385;

    // 0x1816f261f: shr rdx, 0x28
    rdx = t168;

    // 0x1816f2627: adc edx, 0
    rdx = t169;

    // 0x1816f2630: shl rdx, 0x28
    rdx = t170;

    // 0x1816f2634: or rdx, rcx
    rdx = t171;

    // 0x1816f2637: mov rcx, r10
    rcx = v6569;

    // 0x1816f263a: sub rcx, rdx
    rcx = t172;

    // 0x1816f263d: mov rdi, rcx
    rdi = v6659;

    // 0x1816f2640: imul rdi, r15
    rdi = v6667;

    // 0x1816f2670: mov rbx, r9
    rbx = v6716;

    // 0x1816f2684: add r8, rax
    r8 = t173;

    // 0x1816f2687: sub r8, rdx
    r8 = t174;

    // 0x1816f268a: sub r8, rdi
    r8 = t175;

    // 0x1816f2697: add r9, r8
    r9 = t176;

    // 0x1816f269a: add rdx, rdi
    rdx = t177;

    // 0x1816f269d: imul r9, rbx
    r9 = v6766;

    // 0x1816f26a1: add rdx, r9
    rdx = t178;

    // 0x1816f26bc: sub rcx, rdi
    rcx = t179;

    // 0x1816f26bf: sub rcx, r9
    rcx = t180;

    // 0x1816f26ca: sub r10, rbx
    r10 = v6569;

    // 0x1816f26d3: mov r11, r15
    r11 = v6484;

    // 0x1816f26d6: or rax, r14
    rax = v6811;

    // 0x1816f26ee: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5876;

    // 0x1816f26f2: xor rdx, rax
    rdx = t181;

    // 0x1816f26f5: imul rdx, rax
    rdx = t182;

    // 0x1816f26f9: mov rcx, rdx
    rcx = v6898;

    // 0x1816f26fc: shr rcx, 0x3c
    rcx = t183;

    // 0x1816f2700: mov rdi, rdx
    rdi = v6898;

    // 0x1816f2703: shr rdi, 0x20
    rdi = t184;

    // 0x1816f2707: shr rdi, cl
    rdi = t185;

    // 0x1816f270a: xor rdi, rdx
    rdi = t186;

    // 0x1816f270d: imul rdi, rax
    rdi = t187;

    // 0x1816f2711: xor rdi, rsi
    rdi = t188;

    // 0x1816f2714: mov r9, rdi
    r9 = v6938;

    // 0x1816f2728: mov r15, qword ptr [rbp - 0x10]
    r15 = v6346;

    // 0x1816f272c: mov rsi, r15
    rsi = v6960;

    // 0x1816f272f: xor rsi, rax
    rsi = t189;

    // 0x1816f2732: imul rsi, rax
    rsi = t190;

    // 0x1816f2736: mov rcx, rsi
    rcx = v6971;

    // 0x1816f2739: shr rcx, 0x3c
    rcx = t191;

    // 0x1816f273d: mov rdx, rsi
    rdx = v6971;

    // 0x1816f2740: shr rdx, 0x20
    rdx = t192;

    // 0x1816f2744: shr rdx, cl
    rdx = t193;

    // 0x1816f2747: xor rdx, rsi
    rdx = t194;

    // 0x1816f2754: mov rdi, r15
    rdi = v6960;

    // 0x1816f2757: xor rdi, rsi
    rdi = t195;

    // 0x1816f275a: imul rdi, rsi
    rdi = t196;

    // 0x1816f275e: mov rcx, rdi
    rcx = v7018;

    // 0x1816f2761: shr rcx, 0x3c
    rcx = t197;

    // 0x1816f2765: mov r8, rdi
    r8 = v7018;

    // 0x1816f2768: shr r8, 0x20
    r8 = t198;

    // 0x1816f276c: shr r8, cl
    r8 = t199;

    // 0x1816f276f: imul rdx, rax
    rdx = t200;

    // 0x1816f2773: xor r8, rdi
    r8 = t201;

    // 0x1816f2776: imul r8, rsi
    r8 = t202;

    // 0x1816f2784: add rsi, r9
    rsi = t203;

    // 0x1816f2787: imul rsi, qword ptr [rbp - 0x28]
    rsi = t204;

    // 0x1816f2792: mov r12, r13
    r12 = v6190;

    // 0x1816f279f: sub rax, rsi
    rax = t205;

    // 0x1816f27ac: imul rax, rcx
    rax = v7089;

    // 0x1816f27b0: xor r8, rdx
    r8 = t206;

    // 0x1816f27c0: sete r10b
    r10 = t207;

    // 0x1816f27d2: mov r8, r15
    r8 = v6960;

    // 0x1816f27d5: xor r8, rdi
    r8 = t208;

    // 0x1816f27d8: imul r8, rdi
    r8 = t209;

    // 0x1816f27dc: mov rcx, r8
    rcx = v7148;

    // 0x1816f27df: shr rcx, 0x3c
    rcx = t210;

    // 0x1816f27e3: mov r9, r8
    r9 = v7148;

    // 0x1816f27e6: shr r9, 0x20
    r9 = t211;

    // 0x1816f27ea: shr r9, cl
    r9 = t212;

    // 0x1816f27ed: xor r9, r8
    r9 = t213;

    // 0x1816f27f0: imul r9, rdi
    r9 = t214;

    // 0x1816f27f4: xor r9, rdx
    r9 = t215;

    // 0x1816f2804: sete r14b
    r14 = t216;

    // 0x1816f2816: mov r8, r15
    r8 = v6960;

    // 0x1816f2819: xor r8, rdi
    r8 = t217;

    // 0x1816f281c: imul r8, rdi
    r8 = t218;

    // 0x1816f2820: mov rcx, r8
    rcx = v7222;

    // 0x1816f2823: shr rcx, 0x3c
    rcx = t219;

    // 0x1816f2827: mov r9, r8
    r9 = v7222;

    // 0x1816f282a: shr r9, 0x20
    r9 = t220;

    // 0x1816f282e: shr r9, cl
    r9 = t221;

    // 0x1816f2831: xor r9, r8
    r9 = t222;

    // 0x1816f2834: imul r9, rdi
    r9 = t223;

    // 0x1816f2838: xor r9, rdx
    r9 = t224;

    // 0x1816f2848: sete r13b
    r13 = t225;

    // 0x1816f285a: mov r8, r15
    r8 = v6960;

    // 0x1816f285d: xor r8, rdi
    r8 = t226;

    // 0x1816f2860: imul r8, rdi
    r8 = t227;

    // 0x1816f2864: mov rcx, r8
    rcx = v7296;

    // 0x1816f2867: shr rcx, 0x3c
    rcx = t228;

    // 0x1816f286b: mov r9, r8
    r9 = v7296;

    // 0x1816f286e: shr r9, 0x20
    r9 = t229;

    // 0x1816f2872: shr r9, cl
    r9 = t230;

    // 0x1816f2875: xor r9, r8
    r9 = t231;

    // 0x1816f2878: imul r9, rdi
    r9 = t232;

    // 0x1816f287c: xor r9, rdx
    r9 = t233;

    // 0x1816f2886: add rax, rsi
    rax = t234;

    // 0x1816f2889: mov rcx, r9
    rcx = v7336;

    // 0x1816f288c: sub rcx, rax
    rcx = t235;

    // 0x1816f2899: add r9, rcx
    r9 = t236;

    // 0x1816f289c: mov ecx, r14d
    rcx = t237;

    // 0x1816f289f: and cl, r10b
    rcx = t238;

    // 0x1816f28a2: and cl, r13b
    rcx = t239;

    // 0x1816f28a5: movzx ecx, cl
    rcx = t240;

    // 0x1816f28a8: and ecx, r11d
    rcx = t241;

    // 0x1816f28af: imul r9, rcx
    r9 = t242;

    // 0x1816f28bd: mov rdi, rbx
    rdi = v6844;

    // 0x1816f28c0: xor rdi, rsi
    rdi = v7426;

    // 0x1816f28c7: mov rcx, rdi
    rcx = v7437;

    // 0x1816f28ce: mov rdx, rdi
    rdx = v7437;

    // 0x1816f28d8: add r9, rax
    r9 = t243;

    // 0x1816f28ec: mov rsi, rbx
    rsi = v6844;

    // 0x1816f28ef: mov r10, rbx
    r10 = v6844;

    // 0x1816f28f2: xor rsi, rax
    rsi = v7485;

    // 0x1816f28f9: mov rcx, rsi
    rcx = v7498;

    // 0x1816f2900: mov rdi, rsi
    rdi = v7498;

    // 0x1816f2914: mov r11, r12
    r11 = v7085;

    // 0x1816f291b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6716;

    // 0x1816f292b: sub r13, r9
    r13 = t244;

    // 0x1816f2935: imul r13, rax
    r13 = v7564;

    // 0x1816f295e: mov rsi, r10
    rsi = v7489;

    // 0x1816f2961: mov r14, r10
    r14 = v7489;

    // 0x1816f2964: xor rsi, rax
    rsi = v7624;

    // 0x1816f296b: mov rcx, rsi
    rcx = v7637;

    // 0x1816f2972: mov rdi, rsi
    rdi = v7637;

    // 0x1816f29a5: mov rsi, r14
    rsi = v7628;

    // 0x1816f29af: xor rsi, rax
    rsi = v7700;

    // 0x1816f29b6: mov rcx, rsi
    rcx = v7722;

    // 0x1816f29bd: mov rdi, rsi
    rdi = v7722;

    // 0x1816f29fc: mov r8, r14
    r8 = v7628;

    // 0x1816f29ff: xor r8, rsi
    r8 = v7813;

    // 0x1816f2a06: mov rcx, r8
    rcx = v7824;

    // 0x1816f2a0d: mov rdi, r8
    rdi = v7824;

    // 0x1816f2a21: sub rdi, r9
    rdi = t245;

    // 0x1816f2a24: sub rdi, r13
    rdi = t246;

    // 0x1816f2a31: mov r10, r15
    r10 = v6960;

    // 0x1816f2a34: xor r10, rdx
    r10 = t247;

    // 0x1816f2a37: imul r10, rdx
    r10 = t248;

    // 0x1816f2a3b: mov rcx, r10
    rcx = v7898;

    // 0x1816f2a3e: shr rcx, 0x3c
    rcx = t249;

    // 0x1816f2a42: mov rsi, r10
    rsi = v7898;

    // 0x1816f2a45: shr rsi, 0x20
    rsi = t250;

    // 0x1816f2a49: shr rsi, cl
    rsi = t251;

    // 0x1816f2a56: add r8, rdi
    r8 = t252;

    // 0x1816f2a59: xor rsi, r10
    rsi = t253;

    // 0x1816f2a5c: imul rsi, rdx
    rsi = t254;

    // 0x1816f2a6a: mov rdi, r15
    rdi = v6960;

    // 0x1816f2a6d: xor rdi, rdx
    rdi = t255;

    // 0x1816f2a70: imul rdi, rdx
    rdi = t256;

    // 0x1816f2a74: mov rcx, rdi
    rcx = v7959;

    // 0x1816f2a77: shr rcx, 0x3c
    rcx = t257;

    // 0x1816f2a7b: mov r10, rdi
    r10 = v7959;

    // 0x1816f2a7e: shr r10, 0x20
    r10 = t258;

    // 0x1816f2a82: shr r10, cl
    r10 = t259;

    // 0x1816f2a85: xor r10, rdi
    r10 = t260;

    // 0x1816f2a88: imul r10, rdx
    r10 = t261;

    // 0x1816f2a8c: xor r10, rsi
    r10 = t262;

    // 0x1816f2a99: xor rdx, r10
    rdx = t263;

    // 0x1816f2aa6: mov r14, r15
    r14 = v6960;

    // 0x1816f2aa9: xor r14, r10
    r14 = t264;

    // 0x1816f2aac: imul r14, r10
    r14 = t265;

    // 0x1816f2ab0: mov rcx, r14
    rcx = v8026;

    // 0x1816f2ab3: shr rcx, 0x3c
    rcx = t266;

    // 0x1816f2ab7: mov rdi, r14
    rdi = v8026;

    // 0x1816f2aba: shr rdi, 0x20
    rdi = t267;

    // 0x1816f2abe: shr rdi, cl
    rdi = t268;

    // 0x1816f2ac1: xor rdi, r14
    rdi = t269;

    // 0x1816f2ac4: imul rdi, r10
    rdi = t270;

    // 0x1816f2ac8: xor rdi, rsi
    rdi = t271;

    // 0x1816f2ad5: mov rbx, r15
    rbx = v6960;

    // 0x1816f2ad8: xor rbx, r10
    rbx = t272;

    // 0x1816f2adb: imul rbx, r10
    rbx = t273;

    // 0x1816f2adf: mov rcx, rbx
    rcx = v8084;

    // 0x1816f2ae2: shr rcx, 0x3c
    rcx = t274;

    // 0x1816f2ae6: mov r14, rbx
    r14 = v8084;

    // 0x1816f2ae9: shr r14, 0x20
    r14 = t275;

    // 0x1816f2aed: shr r14, cl
    r14 = t276;

    // 0x1816f2afa: xor rcx, rdi
    rcx = t277;

    // 0x1816f2afd: or rcx, rdx
    rcx = t278;

    // 0x1816f2b00: xor r14, rbx
    r14 = t279;

    // 0x1816f2b03: imul r14, r10
    r14 = t280;

    // 0x1816f2b07: xor r14, rsi
    r14 = t281;

    // 0x1816f2b14: xor r10, r14
    r10 = t282;

    // 0x1816f2b21: mov r12, rax
    r12 = v8158;

    // 0x1816f2b24: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6811;

    // 0x1816f2b2d: lea rax, [r8 + r13]
    rax = v7585;

    // 0x1816f2b31: add rax, r9
    rax = t283;

    // 0x1816f2b3e: sub rdx, rax
    rdx = t284;

    // 0x1816f2b50: or r10, rcx
    r10 = t285;

    // 0x1816f2b53: sete r14b
    r14 = t286;

    // 0x1816f2b61: mov r10, r15
    r10 = v6960;

    // 0x1816f2b64: xor r10, rbx
    r10 = t287;

    // 0x1816f2b67: imul r10, rbx
    r10 = t288;

    // 0x1816f2b6b: mov rcx, r10
    rcx = v8246;

    // 0x1816f2b6e: mov r15, r10
    r15 = v8246;

    // 0x1816f2b71: shr rcx, 0x3c
    rcx = t289;

    // 0x1816f2b75: shr r10, 0x20
    r10 = t290;

    // 0x1816f2b79: shr r10, cl
    r10 = t291;

    // 0x1816f2b7c: xor r10, r15
    r10 = t292;

    // 0x1816f2b7f: imul r10, rbx
    r10 = t293;

    // 0x1816f2b83: xor r10, rsi
    r10 = t294;

    // 0x1816f2b8d: mov rcx, r10
    rcx = v8286;

    // 0x1816f2b90: sub rcx, r9
    rcx = t295;

    // 0x1816f2b93: sub rcx, r13
    rcx = t296;

    // 0x1816f2b96: sub rcx, r8
    rcx = v8314;

    // 0x1816f2b99: sub rcx, rdx
    rcx = v8322;

    // 0x1816f2ba6: add rsi, rcx
    rsi = t297;

    // 0x1816f2ba9: add rax, qword ptr [rbp - 0x90]
    rax = t298;

    // 0x1816f2bb0: add rax, rdx
    rax = v8348;

    // 0x1816f2bbd: add rcx, rax
    rcx = t299;

    // 0x1816f2bc0: mov r13, r14
    r13 = v8233;

    // 0x1816f2bd1: add rcx, rsi
    rcx = v8366;

    // 0x1816f2bd4: mov r9, rcx
    r9 = v8398;

    // 0x1816f2bdb: mov rax, qword ptr [rbp - 0x20]
    rax = v6359;

    // 0x1816f2bdf: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6542;

    // 0x1816f2be3: sub rax, rdx
    rax = t300;

    // 0x1816f2be6: or r13, r11
    r13 = v8202;

    // 0x1816f2bed: mov r14, qword ptr [rbp - 0x50]
    r14 = v7572;

    // 0x1816f2bf1: or r13, r14
    r13 = v8449;

    // 0x1816f2bf4: mov r10, qword ptr [rbp - 0x88]
    r10 = v7097;

    // 0x1816f2bfb: or r10, qword ptr [rbp - 0x78]
    r10 = t301;

    // 0x1816f2bff: mov r8, r13
    r8 = v8451;

    // 0x1816f2c02: or r8, r10
    r8 = t302;

    // 0x1816f2c05: mov rsi, r12
    rsi = v8169;

    // 0x1816f2c08: or r8, r12
    r8 = v8469;

    // 0x1816f2c0b: imul rax, r8
    rax = t303;

    // 0x1816f2c0f: add rax, rdx
    rax = t304;

    // 0x1816f2c12: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7628;

    // 0x1816f2c19: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6872;

    // 0x1816f2c28: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5352;

    // 0x1816f2c38: mov rax, qword ptr [rbp - 0x40]
    rax = v7085;

    // 0x1816f2c47: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6372;

    // 0x1816f2c4e: sub rbx, rcx
    rbx = v8553;

    // 0x1816f2c51: mov r9, qword ptr [rbp - 0x28]
    r9 = v6161;

    // 0x1816f2c55: or r9d, r10d
    r9 = t305;

    // 0x1816f2c65: mov rdi, rsi
    rdi = v8476;

    // 0x1816f2c6c: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6385;

    // 0x1816f2c73: sub r15, rcx
    r15 = v8602;

    // 0x1816f2c7a: sub r15, r9
    r15 = v8604;

    // 0x1816f2c7d: sub rbx, r9
    rbx = v8555;

    // 0x1816f2c80: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8202;

    // 0x1816f2c88: add r11, r15
    r11 = v8632;

    // 0x1816f2c8b: mov r9, rbx
    r9 = v8622;

    // 0x1816f2c8e: sub r9, r15
    r9 = v8644;

    // 0x1816f2c91: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8376;

    // 0x1816f2c9c: add r9, r11
    r9 = v8636;

    // 0x1816f2cb1: mov rax, qword ptr [rbp - 0x68]
    rax = v5876;

    // 0x1816f2cb5: sub rax, r9
    rax = t306;

    // 0x1816f2cc2: add rax, r11
    rax = t307;

    // 0x1816f2cc5: mov rbx, r10
    rbx = v8460;

    // 0x1816f2cc8: or rbx, r14
    rbx = t308;

    // 0x1816f2ccb: or rbx, rdi
    rbx = v8710;

    // 0x1816f2cce: imul rbx, rax
    rbx = t309;

    // 0x1816f2cd2: add r9, rbx
    r9 = t310;

    // 0x1816f2cd5: mov r15, qword ptr [rbp - 0xd8]
    r15 = v6217;

    // 0x1816f2cdc: sub r15, r9
    r15 = t311;

    // 0x1816f2cdf: add r15, r11
    r15 = t312;

    // 0x1816f2ce6: sub rax, r15
    rax = v8700;

    // 0x1816f2ce9: sub rax, rbx
    rax = t313;

    // 0x1816f2cec: add r15, r9
    r15 = v8728;

    // 0x1816f2cf9: add r9, r15
    r9 = t314;

    // 0x1816f2d00: add r9, rax
    r9 = v8784;

    // 0x1816f2d15: mov r11, qword ptr [rbp - 0xe8]
    r11 = v6235;

    // 0x1816f2d1c: imul r9, r11
    r9 = t315;

    // 0x1816f2d2d: imul rax, r11
    rax = t316;

    // 0x1816f2d31: imul rax, r8
    rax = t317;

    // 0x1816f2d35: add rax, r9
    rax = t318;

    // 0x1816f2d40: mov r11, r10
    r11 = v8460;

    // 0x1816f2d43: mov rax, qword ptr [rbp - 0x118]
    rax = v5670;

    // 0x1816f2d4a: imul r11, rax
    r11 = t319;

    // 0x1816f2d58: imul rbx, r11
    rbx = t320;

    // 0x1816f2d5c: add rbx, qword ptr [rbp - 0x80]
    rbx = t321;

    // 0x1816f2d6a: imul r15, rax
    r15 = t322;

    // 0x1816f2d78: imul rax, r11
    rax = t323;

    // 0x1816f2d7c: add rax, r15
    rax = t324;

    // 0x1816f2d7f: or r13, rdi
    r13 = v8451;

    // 0x1816f2d82: imul rax, r13
    rax = v8893;

    // 0x1816f2d86: add rax, rbx
    rax = t325;

    // 0x1816f2d91: imul r8, qword ptr [rbp - 0xf8]
    r8 = t326;

    // 0x1816f2d99: add r8, r9
    r8 = t327;

    // 0x1816f2da4: mov rax, qword ptr [rbp - 0xf0]
    rax = v6387;

    // 0x1816f2dab: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8501;

    // 0x1816f2daf: sub rax, rcx
    rax = v8954;

    // 0x1816f2db5: mov r15, qword ptr [rbp - 0x20]
    r15 = v8431;

    // 0x1816f2db9: or rdx, r15
    rdx = v8973;

    // 0x1816f2dbc: or rdx, rdi
    rdx = v8596;

    // 0x1816f2dc3: add rdx, rcx
    rdx = v8956;

    // 0x1816f2dd8: mov rax, qword ptr [rbp - 0x100]
    rax = v6400;

    // 0x1816f2ddf: imul rcx, rax
    rcx = t328;

    // 0x1816f2ded: mov r8, rax
    r8 = v9014;

    // 0x1816f2df0: imul r8, rdx
    r8 = t329;

    // 0x1816f2df4: mov r13, qword ptr [rbp - 0x40]
    r13 = v7085;

    // 0x1816f2e0b: imul r9, rax
    r9 = t330;

    // 0x1816f2e12: imul rdx, rax
    rdx = t331;

    // 0x1816f2e16: and rax, 0xffffffffffffff00
    rax = t332;

    // 0x1816f2e20: or r11, rax
    r11 = t333;

    // 0x1816f2e2d: imul rax, r11
    rax = t334;

    // 0x1816f2e31: add rax, r8
    rax = t335;

    // 0x1816f2e34: mov r11, qword ptr [rbp - 0x50]
    r11 = v7572;

    // 0x1816f2e38: or r11, rdi
    r11 = v9094;

    // 0x1816f2e3b: imul rax, r10
    rax = t336;

    // 0x1816f2e3f: add rcx, rax
    rcx = t337;

    // 0x1816f2e42: sub r9, rax
    r9 = t338;

    // 0x1816f2e45: sub rdx, rax
    rdx = t339;

    // 0x1816f2e48: imul r9, r11
    r9 = v9115;

    // 0x1816f2e4c: add rcx, r9
    rcx = t340;

    // 0x1816f2e4f: sub rdx, r9
    rdx = t341;

    // 0x1816f2e56: add rdx, rcx
    rdx = v9135;

    // 0x1816f2e61: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6426;

    // 0x1816f2e79: mov r8, qword ptr [rbp - 0x110]
    r8 = v6413;

    // 0x1816f2e93: mov al, byte ptr [rbp - 2]
    rax = t342;

    // 0x1816f2e96: and al, byte ptr [rbp - 3]
    rax = t343;

    // 0x1816f2e99: and al, byte ptr [rbp - 4]
    rax = t344;

    // 0x1816f2e9c: movzx ecx, al
    rcx = t345;

    // 0x1816f2e9f: mov rax, qword ptr [rbp - 0x70]
    rax = v5780;

    // 0x1816f2ea3: and ecx, eax
    rcx = t346;

    // 0x1816f2ea8: mov rdi, r13
    rdi = v9028;

    // 0x1816f2eb3: mov r9, qword ptr [rbp - 0x60]
    r9 = v6716;

    // 0x1816f2ecd: or ecx, edi
    rcx = t347;

    // 0x1816f2ecf: or ecx, esi
    rcx = t347;

    // 0x1816f2ed1: or ecx, ebx
    rcx = t347;

    // 0x1816f2ed3: mov rax, rcx
    rax = v9327;

    // 0x1816f2ed6: mul rdx
    rax = t348;
    rdx = t349;

    // 0x1816f2edd: add rdx, r8
    rdx = v9337;

    // 0x1816f2ee0: add rax, qword ptr [rbp - 0x120]
    rax = t350;

    // 0x1816f2ee7: adc rdx, qword ptr [rbp - 0x128]
    rdx = t351;

    // 0x1816f2f08: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6938;

    // 0x1816f2f0f: sub rax, rcx
    rax = t352;

    // 0x1816f2f12: imul rax, qword ptr [rbp - 0x88]
    rax = v9395;

    // 0x1816f2f1a: add rax, rcx
    rax = t353;

    // 0x1816f2f1d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7336;

    // 0x1816f2f24: sub rdx, rax
    rdx = t354;

    // 0x1816f2f31: add rcx, rdx
    rcx = t355;

    // 0x1816f2f34: imul rcx, qword ptr [rbp - 0x78]
    rcx = t356;

    // 0x1816f2f39: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8286;

    // 0x1816f2f40: sub rdx, rax
    rdx = t357;

    // 0x1816f2f43: sub rdx, rcx
    rdx = t358;

    // 0x1816f2f46: mov rdi, rdx
    rdi = v9449;

    // 0x1816f2f53: add rdx, rdi
    rdx = t359;

    // 0x1816f2f56: add rax, qword ptr [rbp - 0x90]
    rax = t360;

    // 0x1816f2f5d: add rax, rcx
    rax = t361;

    // 0x1816f2f6a: add rcx, rax
    rcx = t362;

    // 0x1816f2f6d: mov r8, rsi
    r8 = v8654;

    // 0x1816f2f74: add rcx, rdx
    rcx = v9487;

    // 0x1816f2f89: imul rcx, qword ptr [rbp - 0x28]
    rcx = t363;

    // 0x1816f2f98: lea rax, [rcx + rdx]
    rax = t364;

    // 0x1816f2f9c: imul rax, r10
    rax = t365;

    // 0x1816f2fa0: sub rcx, rax
    rcx = t366;

    // 0x1816f2fad: add rsi, rcx
    rsi = t367;

    // 0x1816f2fb0: imul rsi, r11
    rsi = v9544;

    // 0x1816f2fb4: sub rcx, rsi
    rcx = t368;

    // 0x1816f2fc1: add rdi, rcx
    rdi = t369;

    // 0x1816f2fc9: sub rcx, rdi
    rcx = v9556;

    // 0x1816f2fcc: add rcx, rdx
    rcx = t370;

    // 0x1816f2fd3: add rax, qword ptr [rbp - 0x138]
    rax = t371;

    // 0x1816f2fda: add rax, rsi
    rax = t372;

    // 0x1816f2fdd: add rax, rdi
    rax = v9606;

    // 0x1816f2fe0: add rax, rcx
    rax = v9614;

    // 0x1816f2fe3: add rax, qword ptr [rbp - 0x10]
    rax = t373;

    // 0x1816f2ff1: add rcx, rax
    rcx = t374;

    // 0x1816f2ffb: pop rbp
    rbp = v5643;

    // 0x1803af5ae: mov rsp, r12
    rsp = v8514;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8489;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8660;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8796;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8840;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8935;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v8993;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9155;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t375;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803af5be: call qword ptr [rax + 0x10]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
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
    *(uint8_t*)0x7fff001fee7f = t383;
    *(uint8_t*)0x7fff001fee7e = t384;
    *(uint8_t*)0x7fff001fee7d = t385;
    *(uint8_t*)0x7fff001fee7c = t386;
    *(uint8_t*)0x7fff001fee7b = t387;
    *(uint8_t*)0x7fff001fee7a = t388;
    *(uint8_t*)0x7fff001fee79 = t389;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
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
    *(uint8_t*)0x7fff001feebf = t397;
    *(uint8_t*)0x7fff001feebe = t398;
    *(uint8_t*)0x7fff001feebd = t399;
    *(uint8_t*)0x7fff001feebc = t400;
    *(uint8_t*)0x7fff001feebb = t401;
    *(uint8_t*)0x7fff001feeba = t402;
    *(uint8_t*)0x7fff001feeb9 = t403;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t404;
    *(uint8_t*)0x7fff001feec6 = t405;
    *(uint8_t*)0x7fff001feec5 = t406;
    *(uint8_t*)0x7fff001feec4 = t407;
    *(uint8_t*)0x7fff001feec3 = t408;
    *(uint8_t*)0x7fff001feec2 = t409;
    *(uint8_t*)0x7fff001feec1 = t410;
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
    *(uint8_t*)0x7fff001feee7 = t411;
    *(uint8_t*)0x7fff001feee6 = t412;
    *(uint8_t*)0x7fff001feee5 = t413;
    *(uint8_t*)0x7fff001feee4 = t414;
    *(uint8_t*)0x7fff001feee3 = t415;
    *(uint8_t*)0x7fff001feee2 = t416;
    *(uint8_t*)0x7fff001feee1 = t417;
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
    *(uint8_t*)0x7fff001feeff = t418;
    *(uint8_t*)0x7fff001feefe = t419;
    *(uint8_t*)0x7fff001feefd = t420;
    *(uint8_t*)0x7fff001feefc = t421;
    *(uint8_t*)0x7fff001feefb = t422;
    *(uint8_t*)0x7fff001feefa = t423;
    *(uint8_t*)0x7fff001feef9 = t424;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t425;
    *(uint8_t*)0x7fff001fef0e = t426;
    *(uint8_t*)0x7fff001fef0d = t427;
    *(uint8_t*)0x7fff001fef0c = t428;
    *(uint8_t*)0x7fff001fef0b = t429;
    *(uint8_t*)0x7fff001fef0a = t430;
    *(uint8_t*)0x7fff001fef09 = t431;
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
    *(uint8_t*)0x7fff001fef37 = t432;
    *(uint8_t*)0x7fff001fef36 = t433;
    *(uint8_t*)0x7fff001fef35 = t434;
    *(uint8_t*)0x7fff001fef34 = t435;
    *(uint8_t*)0x7fff001fef33 = t436;
    *(uint8_t*)0x7fff001fef32 = t437;
    *(uint8_t*)0x7fff001fef31 = t438;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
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
    *(uint8_t*)0x7fff001fef7f = t446;
    *(uint8_t*)0x7fff001fef7e = t447;
    *(uint8_t*)0x7fff001fef7d = t448;
    *(uint8_t*)0x7fff001fef7c = t449;
    *(uint8_t*)0x7fff001fef7b = t450;
    *(uint8_t*)0x7fff001fef7a = t451;
    *(uint8_t*)0x7fff001fef79 = t452;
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
    *(uint8_t*)0x7fff001fefbf = t453;
    *(uint8_t*)0x7fff001fefbe = t454;
    *(uint8_t*)0x7fff001fefbd = t455;
    *(uint8_t*)0x7fff001fefbc = t456;
    *(uint8_t*)0x7fff001fefbb = t457;
    *(uint8_t*)0x7fff001fefba = t458;
    *(uint8_t*)0x7fff001fefb9 = t459;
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

    // 0x1803c9dba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b29e50: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b29e61: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b8d1e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t453;
    *(uint8_t*)0x7fff001fee36 = t454;
    *(uint8_t*)0x7fff001fee35 = t455;
    *(uint8_t*)0x7fff001fee34 = t456;
    *(uint8_t*)0x7fff001fee33 = t457;
    *(uint8_t*)0x7fff001fee32 = t458;
    *(uint8_t*)0x7fff001fee31 = t459;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b8d203: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x180b8d22d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1a36cd36a6772ba3;

    // 0x180b8d23e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1a36cd36a6772ba4;

    // 0x180b8d250: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x7e3d79ef46adf1e8;

    // 0x180b8d260: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x7e3d79ef46adf1e7;

    // 0x180b8d298: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xfc58f40fd68c648e;

    // 0x180b8d2c6: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2939;

    // 0x180b8d2d3: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t460;
    *(uint8_t*)0x7fff001fee16 = t461;
    *(uint8_t*)0x7fff001fee15 = t462;
    *(uint8_t*)0x7fff001fee14 = t463;
    *(uint8_t*)0x7fff001fee13 = t464;
    *(uint8_t*)0x7fff001fee12 = t465;
    *(uint8_t*)0x7fff001fee11 = t466;
    *(uint64_t*)0x7fff001fee10 = v3007;

    // 0x180b8d30b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3069;

    // 0x180b8d434: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8316d88d2f181fc2;

    // 0x180b8d469: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3476;

    // 0x180b8d4f6: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3647;

    // 0x180b8d554: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbb7f1b30c7484598;

    // 0x180b8d589: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3816;

    // 0x180b8d597: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3845;

    // 0x180b8d64b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t467;
    *(uint8_t*)0x7fff001fedb6 = t468;
    *(uint8_t*)0x7fff001fedb5 = t469;
    *(uint8_t*)0x7fff001fedb4 = t470;
    *(uint8_t*)0x7fff001fedb3 = t471;
    *(uint8_t*)0x7fff001fedb2 = t472;
    *(uint8_t*)0x7fff001fedb1 = t473;
    *(uint64_t*)0x7fff001fedb0 = v4054;

    // 0x180b8d666: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t474;
    *(uint8_t*)0x7fff001fedbe = t475;
    *(uint8_t*)0x7fff001fedbd = t476;
    *(uint8_t*)0x7fff001fedbc = t477;
    *(uint8_t*)0x7fff001fedbb = t478;
    *(uint8_t*)0x7fff001fedba = t479;
    *(uint8_t*)0x7fff001fedb9 = t480;
    *(uint64_t*)0x7fff001fedb8 = v4094;

    // 0x180b8d66d: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2811;

    // 0x180b8d686: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4144;

    // 0x180b8d6dd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t481;
    *(uint8_t*)0x7fff001fedd6 = t482;
    *(uint8_t*)0x7fff001fedd5 = t483;
    *(uint8_t*)0x7fff001fedd4 = t484;
    *(uint8_t*)0x7fff001fedd3 = t485;
    *(uint8_t*)0x7fff001fedd2 = t486;
    *(uint8_t*)0x7fff001fedd1 = t487;
    *(uint64_t*)0x7fff001fedd0 = v4246;

    // 0x180b8d707: movzx ecx, sil
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x180b8d70b: and r10d, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x180b8d70e: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t491;
    *(uint8_t*)0x7fff001fedae = t492;
    *(uint8_t*)0x7fff001fedad = t493;
    *(uint8_t*)0x7fff001fedac = t494;
    *(uint8_t*)0x7fff001fedab = t495;
    *(uint8_t*)0x7fff001fedaa = t496;
    *(uint8_t*)0x7fff001feda9 = t497;
    *(uint64_t*)0x7fff001feda8 = v4309;

    // 0x180b8d7fc: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4591;

    // 0x180b8d804: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4604;

    // 0x180b8d83a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4670;

    // 0x180b8d845: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4683;

    // 0x180b8d850: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t498;
    *(uint8_t*)0x7fff001fedc6 = t499;
    *(uint8_t*)0x7fff001fedc5 = t500;
    *(uint8_t*)0x7fff001fedc4 = t501;
    *(uint8_t*)0x7fff001fedc3 = t502;
    *(uint8_t*)0x7fff001fedc2 = t503;
    *(uint8_t*)0x7fff001fedc1 = t504;
    *(uint64_t*)0x7fff001fedc0 = v4696;

    // 0x180b8d86a: mov qword ptr [rcx + r10], rsi
    *(uint64_t*)0x7fff001fed88 = v4715;

    // 0x180b8d892: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe39f255c07e57367;

    // 0x180b8d902: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4814;

    // 0x180b8d918: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t505;
    *(uint8_t*)0x7fff001fee16 = t506;
    *(uint8_t*)0x7fff001fee15 = t507;
    *(uint8_t*)0x7fff001fee14 = t508;
    *(uint8_t*)0x7fff001fee13 = t509;
    *(uint8_t*)0x7fff001fee12 = t510;
    *(uint8_t*)0x7fff001fee11 = t511;
    *(uint64_t*)0x7fff001fee10 = v4945;

    // 0x180b8d945: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t512;
    *(uint8_t*)0x7fff001fee46 = t513;
    *(uint8_t*)0x7fff001fee45 = t514;
    *(uint8_t*)0x7fff001fee44 = t515;
    *(uint8_t*)0x7fff001fee43 = t516;
    *(uint8_t*)0x7fff001fee42 = t517;
    *(uint8_t*)0x7fff001fee41 = t518;
    *(uint64_t*)0x7fff001fee40 = v4928;

    // 0x180b8d970: movzx edx, dl
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x180b8d973: and ecx, edx
    *(bytes<0>*)<sym> = t521;

    // 0x180b8d975: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4975;

    // 0x180b8d995: mov qword ptr [r15 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t522;
    *(uint8_t*)0x7fff001fef06 = t523;
    *(uint8_t*)0x7fff001fef05 = t524;
    *(uint8_t*)0x7fff001fef04 = t525;
    *(uint8_t*)0x7fff001fef03 = t526;
    *(uint8_t*)0x7fff001fef02 = t527;
    *(uint8_t*)0x7fff001fef01 = t528;
    *(uint64_t*)0x7fff001fef00 = v5094;

    // 0x180b8da6f: mov qword ptr [r12 + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t529;
    *(uint8_t*)0x7fff001fefbe = t530;
    *(uint8_t*)0x7fff001fefbd = t531;
    *(uint8_t*)0x7fff001fefbc = t532;
    *(uint8_t*)0x7fff001fefbb = t533;
    *(uint8_t*)0x7fff001fefba = t534;
    *(uint8_t*)0x7fff001fefb9 = t535;
    *(uint64_t*)0x7fff001fefb8 = v5344;

    // 0x180b8dad7: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5483;

    // 0x180b8dadf: mov qword ptr [r12 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = 0x61;
    *(uint8_t*)0x7fff001fefe6 = 0xc0;
    *(uint8_t*)0x7fff001fefe5 = 0x14;
    *(uint8_t*)0x7fff001fefe4 = 0x8;
    *(uint8_t*)0x7fff001fefe3 = 0xb3;
    *(uint8_t*)0x7fff001fefe2 = 0x61;
    *(uint8_t*)0x7fff001fefe1 = 0xfa;
    *(uint64_t*)0x7fff001fefe0 = v5186;

    // 0x1816f22ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t536;
    *(uint8_t*)0x7fff001fee36 = t537;
    *(uint8_t*)0x7fff001fee35 = t538;
    *(uint8_t*)0x7fff001fee34 = t539;
    *(uint8_t*)0x7fff001fee33 = t540;
    *(uint8_t*)0x7fff001fee32 = t541;
    *(uint8_t*)0x7fff001fee31 = t542;
    *(uint64_t*)0x7fff001fee30 = v5643;

    // 0x1816f22ff: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t543;
    *(uint8_t*)0x7fff001fed1e = t544;
    *(uint8_t*)0x7fff001fed1d = t545;
    *(uint8_t*)0x7fff001fed1c = t546;
    *(uint8_t*)0x7fff001fed1b = t547;
    *(uint8_t*)0x7fff001fed1a = t548;
    *(uint8_t*)0x7fff001fed19 = t549;
    *(uint64_t*)0x7fff001fed18 = v5670;

    // 0x1816f2314: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t550;
    *(uint8_t*)0x7fff001fedb6 = t551;
    *(uint8_t*)0x7fff001fedb5 = t552;
    *(uint8_t*)0x7fff001fedb4 = t553;
    *(uint8_t*)0x7fff001fedb3 = t554;
    *(uint8_t*)0x7fff001fedb2 = t555;
    *(uint8_t*)0x7fff001fedb1 = t556;
    *(uint64_t*)0x7fff001fedb0 = v5685;

    // 0x1816f2333: cmp rcx, rax
    *(bytes<0>*)<sym> = t557;

    // 0x1816f2336: mov edi, r14d
    *(bytes<0>*)<sym> = t558;

    // 0x1816f2339: adc edi, 0
    *(bytes<0>*)<sym> = t559;

    // 0x1816f2357: cmp r9, rax
    *(bytes<0>*)<sym> = 0x34d09a3082685ffa;

    // 0x1816f235d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5780;

    // 0x1816f237c: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x6e;
    *(uint8_t*)0x7fff001fed06 = 0x81;
    *(uint8_t*)0x7fff001fed05 = 0xce;
    *(uint8_t*)0x7fff001fed04 = 0x85;
    *(uint8_t*)0x7fff001fed03 = 0x9c;
    *(uint8_t*)0x7fff001fed02 = 0x90;
    *(uint8_t*)0x7fff001fed01 = 0xe3;
    *(uint64_t*)0x7fff001fed00 = v5809;

    // 0x1816f2392: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xdd;
    *(uint8_t*)0x7fff001fed16 = 0x2a;
    *(uint8_t*)0x7fff001fed15 = 0xb9;
    *(uint8_t*)0x7fff001fed14 = 0x3e;
    *(uint8_t*)0x7fff001fed13 = 0x74;
    *(uint8_t*)0x7fff001fed12 = 0xcd;
    *(uint8_t*)0x7fff001fed11 = 0xa0;
    *(uint64_t*)0x7fff001fed10 = v5836;

    // 0x1816f23a0: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v5855;

    // 0x1816f2424: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t560;
    *(uint8_t*)0x7fff001fedce = t561;
    *(uint8_t*)0x7fff001fedcd = t562;
    *(uint8_t*)0x7fff001fedcc = t563;
    *(uint8_t*)0x7fff001fedcb = t564;
    *(uint8_t*)0x7fff001fedca = t565;
    *(uint8_t*)0x7fff001fedc9 = t566;
    *(uint64_t*)0x7fff001fedc8 = v5876;

    // 0x1816f2495: cmp r11, rcx
    *(bytes<0>*)<sym> = t567;

    // 0x1816f24a0: and ecx, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x1816f24a5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t569;
    *(uint8_t*)0x7fff001fee0e = t570;
    *(uint8_t*)0x7fff001fee0d = t571;
    *(uint8_t*)0x7fff001fee0c = t572;
    *(uint8_t*)0x7fff001fee0b = t573;
    *(uint8_t*)0x7fff001fee0a = t574;
    *(uint8_t*)0x7fff001fee09 = t575;
    *(uint64_t*)0x7fff001fee08 = v6161;

    // 0x1816f24d0: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v5352;

    // 0x1816f24df: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t576;
    *(uint8_t*)0x7fff001fed5e = t577;
    *(uint8_t*)0x7fff001fed5d = t578;
    *(uint8_t*)0x7fff001fed5c = t579;
    *(uint8_t*)0x7fff001fed5b = t580;
    *(uint8_t*)0x7fff001fed5a = t581;
    *(uint8_t*)0x7fff001fed59 = t582;
    *(uint64_t*)0x7fff001fed58 = v6217;

    // 0x1816f24ee: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t583;
    *(uint8_t*)0x7fff001fed4e = t584;
    *(uint8_t*)0x7fff001fed4d = t585;
    *(uint8_t*)0x7fff001fed4c = t586;
    *(uint8_t*)0x7fff001fed4b = t587;
    *(uint8_t*)0x7fff001fed4a = t588;
    *(uint8_t*)0x7fff001fed49 = t589;
    *(uint64_t*)0x7fff001fed48 = v6235;

    // 0x1816f250b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t590;
    *(uint8_t*)0x7fff001fed3e = t591;
    *(uint8_t*)0x7fff001fed3d = t592;
    *(uint8_t*)0x7fff001fed3c = t593;
    *(uint8_t*)0x7fff001fed3b = t594;
    *(uint8_t*)0x7fff001fed3a = t595;
    *(uint8_t*)0x7fff001fed39 = t596;
    *(uint64_t*)0x7fff001fed38 = v6254;

    // 0x1816f2525: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t597;
    *(uint8_t*)0x7fff001fecfe = t598;
    *(uint8_t*)0x7fff001fecfd = t599;
    *(uint8_t*)0x7fff001fecfc = t600;
    *(uint8_t*)0x7fff001fecfb = t601;
    *(uint8_t*)0x7fff001fecfa = t602;
    *(uint8_t*)0x7fff001fecf9 = t603;
    *(uint64_t*)0x7fff001fecf8 = v6279;

    // 0x1816f2545: cmp rcx, 0x40
    *(bytes<0>*)<sym> = t604;

    // 0x1816f2549: mov r8d, r14d
    *(bytes<0>*)<sym> = t558;

    // 0x1816f254c: adc r8d, 0
    *(bytes<0>*)<sym> = t605;

    // 0x1816f2554: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t606;
    *(uint8_t*)0x7fff001feda6 = t607;
    *(uint8_t*)0x7fff001feda5 = t608;
    *(uint8_t*)0x7fff001feda4 = t609;
    *(uint8_t*)0x7fff001feda3 = t610;
    *(uint8_t*)0x7fff001feda2 = t611;
    *(uint8_t*)0x7fff001feda1 = t612;
    *(uint64_t*)0x7fff001feda0 = v6333;

    // 0x1816f2560: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t613;
    *(uint8_t*)0x7fff001fee26 = t614;
    *(uint8_t*)0x7fff001fee25 = t615;
    *(uint8_t*)0x7fff001fee24 = t616;
    *(uint8_t*)0x7fff001fee23 = t617;
    *(uint8_t*)0x7fff001fee22 = t618;
    *(uint8_t*)0x7fff001fee21 = t619;
    *(uint64_t*)0x7fff001fee20 = v6346;

    // 0x1816f2569: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t620;
    *(uint8_t*)0x7fff001fee16 = t621;
    *(uint8_t*)0x7fff001fee15 = t622;
    *(uint8_t*)0x7fff001fee14 = t623;
    *(uint8_t*)0x7fff001fee13 = t624;
    *(uint8_t*)0x7fff001fee12 = t625;
    *(uint8_t*)0x7fff001fee11 = t626;
    *(uint64_t*)0x7fff001fee10 = v6359;

    // 0x1816f2572: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t627;
    *(uint8_t*)0x7fff001fed6e = t628;
    *(uint8_t*)0x7fff001fed6d = t629;
    *(uint8_t*)0x7fff001fed6c = t630;
    *(uint8_t*)0x7fff001fed6b = t631;
    *(uint8_t*)0x7fff001fed6a = t632;
    *(uint8_t*)0x7fff001fed69 = t633;
    *(uint64_t*)0x7fff001fed68 = v6372;

    // 0x1816f2589: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6387;

    // 0x1816f2598: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t634;
    *(uint8_t*)0x7fff001fed36 = t635;
    *(uint8_t*)0x7fff001fed35 = t636;
    *(uint8_t*)0x7fff001fed34 = t637;
    *(uint8_t*)0x7fff001fed33 = t638;
    *(uint8_t*)0x7fff001fed32 = t639;
    *(uint8_t*)0x7fff001fed31 = t640;
    *(uint64_t*)0x7fff001fed30 = v6400;

    // 0x1816f25a7: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6413;

    // 0x1816f25b6: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6426;

    // 0x1816f25eb: cmp rcx, 0x30
    *(bytes<0>*)<sym> = t641;

    // 0x1816f25ef: adc r14d, 0
    *(bytes<0>*)<sym> = t642;

    // 0x1816f25fa: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t643;
    *(uint8_t*)0x7fff001fee1e = t644;
    *(uint8_t*)0x7fff001fee1d = t645;
    *(uint8_t*)0x7fff001fee1c = t646;
    *(uint8_t*)0x7fff001fee1b = t647;
    *(uint8_t*)0x7fff001fee1a = t648;
    *(uint8_t*)0x7fff001fee19 = t649;
    *(uint64_t*)0x7fff001fee18 = v6542;

    // 0x1816f2618: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t650;
    *(uint8_t*)0x7fff001fed7e = t651;
    *(uint8_t*)0x7fff001fed7d = t652;
    *(uint8_t*)0x7fff001fed7c = t653;
    *(uint8_t*)0x7fff001fed7b = t654;
    *(uint8_t*)0x7fff001fed7a = t655;
    *(uint8_t*)0x7fff001fed79 = t656;
    *(uint64_t*)0x7fff001fed78 = v6385;

    // 0x1816f2623: cmp rcx, 0x18
    *(bytes<0>*)<sym> = t657;

    // 0x1816f2627: adc edx, 0
    *(bytes<0>*)<sym> = t658;

    // 0x1816f262a: movdqu xmmword ptr [rdi + r14], xmm0
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint8_t*)0x7fff001fece8 = 0xff;
    *(uint8_t*)0x7fff001fece7 = 0xdd;
    *(uint8_t*)0x7fff001fece6 = 0x2a;
    *(uint8_t*)0x7fff001fece5 = 0xb9;
    *(uint8_t*)0x7fff001fece4 = 0x3e;
    *(uint8_t*)0x7fff001fece3 = 0x74;
    *(uint8_t*)0x7fff001fece2 = 0xcd;
    *(uint8_t*)0x7fff001fece1 = 0xa0;
    *(uint128_t*)0x7fff001fece0 = 0xffffffffffffffffdd2ab93e74cda0e2;

    // 0x1816f2651: cmp r13, r8
    *(bytes<0>*)<sym> = 0x80f979fb265f93;

    // 0x1816f2658: mov dword ptr [rbp - 0x34], r11d
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1816f2669: cmp r13, r8
    *(bytes<0>*)<sym> = 0x80f979fb265f94;

    // 0x1816f2673: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6716;

    // 0x1816f26b1: cmp r13, r8
    *(bytes<0>*)<sym> = 0xe91dfd69815d954c;

    // 0x1816f26b8: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6811;

    // 0x1816f26dd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6872;

    // 0x1816f2717: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t659;
    *(uint8_t*)0x7fff001fed56 = t660;
    *(uint8_t*)0x7fff001fed55 = t661;
    *(uint8_t*)0x7fff001fed54 = t662;
    *(uint8_t*)0x7fff001fed53 = t663;
    *(uint8_t*)0x7fff001fed52 = t664;
    *(uint8_t*)0x7fff001fed51 = t665;
    *(uint64_t*)0x7fff001fed50 = v6938;

    // 0x1816f27a5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7097;

    // 0x1816f27bd: cmp r8, rcx
    *(bytes<0>*)<sym> = t666;

    // 0x1816f27c4: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t667;
    *(uint8_t*)0x7fff001fee2c = t667;

    // 0x1816f2801: cmp r9, rcx
    *(bytes<0>*)<sym> = t668;

    // 0x1816f2808: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t669;
    *(uint8_t*)0x7fff001fee2d = t669;

    // 0x1816f2845: cmp r9, rcx
    *(bytes<0>*)<sym> = t670;

    // 0x1816f284c: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t671;
    *(uint8_t*)0x7fff001fee2e = t671;

    // 0x1816f287f: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t672;
    *(uint8_t*)0x7fff001fed66 = t673;
    *(uint8_t*)0x7fff001fed65 = t674;
    *(uint8_t*)0x7fff001fed64 = t675;
    *(uint8_t*)0x7fff001fed63 = t676;
    *(uint8_t*)0x7fff001fed62 = t677;
    *(uint8_t*)0x7fff001fed61 = t678;
    *(uint64_t*)0x7fff001fed60 = v7336;

    // 0x1816f289c: mov ecx, r14d
    *(bytes<0>*)<sym> = t679;

    // 0x1816f28a5: movzx ecx, cl
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x1816f28a8: and ecx, r11d
    *(bytes<0>*)<sym> = t682;

    // 0x1816f28ab: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t683;
    *(uint8_t*)0x7fff001fedbe = t684;
    *(uint8_t*)0x7fff001fedbd = t685;
    *(uint8_t*)0x7fff001fedbc = t686;
    *(uint8_t*)0x7fff001fedbb = t687;
    *(uint8_t*)0x7fff001fedba = t688;
    *(uint8_t*)0x7fff001fedb9 = t689;
    *(uint64_t*)0x7fff001fedb8 = v7404;

    // 0x1816f2917: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0xaf;
    *(uint8_t*)0x7fff001fedf6 = 0x56;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x8b;
    *(uint8_t*)0x7fff001fedf3 = 0x3d;
    *(uint8_t*)0x7fff001fedf2 = 0x94;
    *(uint8_t*)0x7fff001fedf1 = 0x9a;
    *(uint64_t*)0x7fff001fedf0 = v7085;

    // 0x1816f2931: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7572;

    // 0x1816f2948: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb4cee76e7e8175ce;

    // 0x1816f2951: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1816f2990: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd24e87716b200d6a;

    // 0x1816f2997: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816f29a8: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7628;

    // 0x1816f29e5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd629ecbb86b27b97;

    // 0x1816f29ef: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x1816f2b49: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8202;

    // 0x1816f2b86: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t690;
    *(uint8_t*)0x7fff001fed96 = t691;
    *(uint8_t*)0x7fff001fed95 = t692;
    *(uint8_t*)0x7fff001fed94 = t693;
    *(uint8_t*)0x7fff001fed93 = t694;
    *(uint8_t*)0x7fff001fed92 = t695;
    *(uint8_t*)0x7fff001fed91 = t696;
    *(uint64_t*)0x7fff001fed90 = v8286;

    // 0x1816f2bc6: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8376;

    // 0x1816f2bd7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t697;
    *(uint8_t*)0x7fff001fee26 = t698;
    *(uint8_t*)0x7fff001fee25 = t699;
    *(uint8_t*)0x7fff001fee24 = t700;
    *(uint8_t*)0x7fff001fee23 = t701;
    *(uint8_t*)0x7fff001fee22 = t702;
    *(uint8_t*)0x7fff001fee21 = t703;
    *(uint64_t*)0x7fff001fee20 = v8398;

    // 0x1816f2be9: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8431;

    // 0x1816f2c24: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8501;

    // 0x1816f2c2f: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t704;
    *(uint8_t*)0x7fff001fee46 = t705;
    *(uint8_t*)0x7fff001fee45 = t706;
    *(uint8_t*)0x7fff001fee44 = t707;
    *(uint8_t*)0x7fff001fee43 = t708;
    *(uint8_t*)0x7fff001fee42 = t709;
    *(uint8_t*)0x7fff001fee41 = t710;
    *(uint64_t*)0x7fff001fee40 = v8406;

    // 0x1816f2c33: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t711;
    *(uint8_t*)0x7fff001fee7e = t712;
    *(uint8_t*)0x7fff001fee7d = t713;
    *(uint8_t*)0x7fff001fee7c = t714;
    *(uint8_t*)0x7fff001fee7b = t715;
    *(uint8_t*)0x7fff001fee7a = t716;
    *(uint8_t*)0x7fff001fee79 = t717;
    *(uint64_t*)0x7fff001fee78 = v8489;

    // 0x1816f2c55: or r9d, r10d
    *(bytes<0>*)<sym> = t718;

    // 0x1816f2c9f: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8660;

    // 0x1816f2d03: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t719;
    *(uint8_t*)0x7fff001feec6 = t720;
    *(uint8_t*)0x7fff001feec5 = t721;
    *(uint8_t*)0x7fff001feec4 = t722;
    *(uint8_t*)0x7fff001feec3 = t723;
    *(uint8_t*)0x7fff001feec2 = t724;
    *(uint8_t*)0x7fff001feec1 = t725;
    *(uint64_t*)0x7fff001feec0 = v8796;

    // 0x1816f2d38: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t726;
    *(uint8_t*)0x7fff001feefe = t727;
    *(uint8_t*)0x7fff001feefd = t728;
    *(uint8_t*)0x7fff001feefc = t729;
    *(uint8_t*)0x7fff001feefb = t730;
    *(uint8_t*)0x7fff001feefa = t731;
    *(uint8_t*)0x7fff001feef9 = t732;
    *(uint64_t*)0x7fff001feef8 = v8840;

    // 0x1816f2d89: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t733;
    *(uint8_t*)0x7fff001fef06 = t734;
    *(uint8_t*)0x7fff001fef05 = t735;
    *(uint8_t*)0x7fff001fef04 = t736;
    *(uint8_t*)0x7fff001fef03 = t737;
    *(uint8_t*)0x7fff001fef02 = t738;
    *(uint8_t*)0x7fff001fef01 = t739;
    *(uint64_t*)0x7fff001fef00 = v8912;

    // 0x1816f2d9c: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t740;
    *(uint8_t*)0x7fff001fef0e = t741;
    *(uint8_t*)0x7fff001fef0d = t742;
    *(uint8_t*)0x7fff001fef0c = t743;
    *(uint8_t*)0x7fff001fef0b = t744;
    *(uint8_t*)0x7fff001fef0a = t745;
    *(uint8_t*)0x7fff001fef09 = t746;
    *(uint64_t*)0x7fff001fef08 = v8935;

    // 0x1816f2dc6: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8993;

    // 0x1816f2e59: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t747;
    *(uint8_t*)0x7fff001fefbe = t748;
    *(uint8_t*)0x7fff001fefbd = t749;
    *(uint8_t*)0x7fff001fefbc = t750;
    *(uint8_t*)0x7fff001fefbb = t751;
    *(uint8_t*)0x7fff001fefba = t752;
    *(uint8_t*)0x7fff001fefb9 = t753;
    *(uint64_t*)0x7fff001fefb8 = v9155;

    // 0x1816f2e9c: movzx ecx, al
    *(bytes<0>*)<sym> = t754;
    *(bytes<0>*)<sym> = t755;

    // 0x1816f2ea3: and ecx, eax
    *(bytes<0>*)<sym> = t756;

    // 0x1816f2ecd: or ecx, edi
    *(bytes<0>*)<sym> = t757;

    // 0x1816f2eee: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t758;
    *(uint8_t*)0x7fff001fefc6 = t759;
    *(uint8_t*)0x7fff001fefc5 = t760;
    *(uint8_t*)0x7fff001fefc4 = t761;
    *(uint8_t*)0x7fff001fefc3 = t762;
    *(uint8_t*)0x7fff001fefc2 = t763;
    *(uint8_t*)0x7fff001fefc1 = t764;
    *(uint64_t*)0x7fff001fefc0 = v9353;

    // 0x1816f2ef6: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t765;
    *(uint8_t*)0x7fff001fefce = t766;
    *(uint8_t*)0x7fff001fefcd = t767;
    *(uint8_t*)0x7fff001fefcc = t768;
    *(uint8_t*)0x7fff001fefcb = t769;
    *(uint8_t*)0x7fff001fefca = t770;
    *(uint8_t*)0x7fff001fefc9 = t771;
    *(uint64_t*)0x7fff001fefc8 = v9361;

    // 0x1816f2f77: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t772;
    *(uint8_t*)0x7fff001fefde = t773;
    *(uint8_t*)0x7fff001fefdd = t774;
    *(uint8_t*)0x7fff001fefdc = t775;
    *(uint8_t*)0x7fff001fefdb = t776;
    *(uint8_t*)0x7fff001fefda = t777;
    *(uint8_t*)0x7fff001fefd9 = t778;
    *(uint64_t*)0x7fff001fefd8 = v9501;

    // 0x1803af5b1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x1803af5b6;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t779;

    // 0x1803af5be: call qword ptr [rax + 0x10]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x1803af5c1;

    // 0x1420: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
