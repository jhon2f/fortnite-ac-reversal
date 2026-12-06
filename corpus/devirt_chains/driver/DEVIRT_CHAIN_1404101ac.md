# Devirtualized pseudocode — chain driver_1404101ac

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404101ac` |
| seed | `0x44904309d50fd2a6` |
| insns_emulated | `3712` |
| expected_insns | `1001` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a7a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 977 |
| raw mem_writes | 6452 |
| stmts after lifting | 2289 |
| constant-only writes before fold | 1351 |
| constant-only writes after fold  | 1351 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 689 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x48
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a7c
```

## CSE common sub-expressions

```
    t1 = (v4767 ^ v4763)
    t2 = (v4769 * v4763)
    t3 = (v4780 >> 0x3c)
    t4 = (v4789 >> 0x20)
    t5 = (v4791 >> (zext<64>(extract<7:0>(v4782)) & 0x3f))
    t6 = (v4798 ^ v4776)
    t7 = (v4814 ^ v4812)
    t8 = (v4816 * v4812)
    t9 = (v4827 >> 0x3c)
   t10 = (v4836 >> 0x20)
   t11 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t12 = (v4805 * v4763)
   t13 = (v4845 ^ v4823)
   t14 = (v4856 * v4812)
   t15 = (v4852 ^ v4863)
   t16 = (v4876 ^ v4874)
   t17 = (v4878 * v4874)
   t18 = (v4889 >> 0x3c)
   t19 = (v4898 >> 0x20)
   t20 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
   t21 = (v4914 ^ v4867)
   t22 = (v4907 ^ v4885)
   t23 = (v4923 * v4874)
   t24 = (v4930 ^ v4863)
   t25 = (v4941 ^ v4934)
   t26 = (v4943 | v4916)
   t27 = concat(extract<63:8>(v4994), ((v4999 == 1) ? 0x1 : 0x0))
   t28 = (v5005 ^ v5003)
   t29 = (v5009 * v5003)
   t30 = (v5020 >> 0x3c)
   t31 = (v5029 >> 0x20)
   t32 = (v5031 >> (zext<64>(extract<7:0>(v5022)) & 0x3f))
   t33 = concat(extract<63:8>(v4994), 0x0)
   t34 = (v5038 ^ v5016)
   t35 = (v5052 * v5003)
   t36 = (v5059 ^ v4863)
   t37 = concat(0x0, ((v5085 == 1) ? 0x1 : 0x0))
   t38 = (v5093 ^ v5091)
   t39 = (v5095 * v5091)
   t40 = (v5106 >> 0x3c)
   t41 = (v5115 >> 0x20)
   t42 = (v5117 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
   t43 = (v5124 ^ v5102)
   t44 = (v5151 * v5091)
   t45 = (v5158 ^ v4863)
   t46 = (v5198 + v5190)
   t47 = (v5686 ^ v5682)
   t48 = (v5688 * v5682)
   t49 = (v5699 >> 0x3c)
   t50 = (v5708 >> 0x20)
   t51 = (v5710 >> (zext<64>(extract<7:0>(v5701)) & 0x3f))
   t52 = (v5717 ^ v5695)
   t53 = (v5734 * v5682)
   t54 = (v5747 ^ v5745)
   t55 = (v5749 * v5745)
   t56 = (v5760 >> 0x3c)
   t57 = (v5769 >> 0x20)
   t58 = (v5771 >> (zext<64>(extract<7:0>(v5762)) & 0x3f))
   t59 = (v5778 ^ v5756)
   t60 = (v5785 * v5745)
   t61 = (v5792 ^ v5741)
   t62 = (v5892 ^ v5890)
   t63 = (v5894 * v5890)
   t64 = (v5905 >> 0x3c)
   t65 = (v5914 >> 0x20)
   t66 = (v5916 >> (zext<64>(extract<7:0>(v5907)) & 0x3f))
   t67 = (v5923 ^ v5901)
   t68 = (v5947 * v5890)
   t69 = (v5954 ^ v5741)
   t70 = concat(0x2607623f42578c, ((v5973 == 1) ? 0x1 : 0x0))
   t71 = (v5983 ^ v5981)
   t72 = (v5985 * v5981)
   t73 = (v5996 >> 0x3c)
   t74 = (v6005 >> 0x20)
   t75 = (v6007 >> (zext<64>(extract<7:0>(v5998)) & 0x3f))
   t76 = (v6014 ^ v5992)
   t77 = (v6021 * v5981)
   t78 = (v6028 ^ v5741)
   t79 = concat(0x0, ((v6047 == 1) ? 0x1 : 0x0))
   t80 = (v6057 ^ v6055)
   t81 = (v6059 * v6055)
   t82 = (v6070 >> 0x3c)
   t83 = (v6079 >> 0x20)
   t84 = (v6081 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
   t85 = (v6088 ^ v6066)
   t86 = (v6112 * v6055)
   t87 = (v6119 ^ v5741)
   t88 = (v6173 + v6165)
   t89 = concat(0x2607623f42578c, (((v5973 == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)))
   t90 = concat(0x2607623f42578c, ((((v5973 == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)) & ((v6047 == 1) ? 0x1 : 0x0)))
   t91 = zext<?>(v6224)
   t92 = (v6530 - v6532)
   t93 = (v6548 - v6532)
   t94 = (v6667 >> 0x25)
   t95 = (0x48 + v6665)
   t96 = (v6676 & v6680)
   t97 = zext<?>(v6697)
   t98 = (v6698 << 0x25)
   t99 = (v6706 | v6682)
  t100 = (v6720 - v6713)
  t101 = (v6754 - v6713)
  t102 = (v6837 * v6678)
  t103 = (v6908 - v6899)
  t104 = (v6927 & v6680)
  t105 = (v6936 >> 0x25)
  t106 = zext<?>(v6956)
  t107 = zext<?>(v6972)
  t108 = (v6680 & v6910)
  t109 = zext<?>(v6996)
  t110 = (v6997 << 0x25)
  t111 = (v7005 | v6981)
  t112 = (v7019 - v7012)
  t113 = (v7035 - v7012)
  t114 = (v6906 & v7091)
  t115 = (v6897 >> 0x2a)
  t116 = zext<?>(v7125)
  t117 = zext<?>(v7141)
  t118 = (v6910 & v7091)
  t119 = zext<?>(v7165)
  t120 = (v7166 << 0x2a)
  t121 = (v7174 | v7150)
  t122 = (v7188 * v7181)
  t123 = (v7181 - v7045)
  t124 = (v7190 - v7045)
  t125 = concat(0x0, ((v5861 == 1) ? 0x1 : 0x0))
  t126 = concat(0x0, (((v5861 == 1) ? 0x1 : 0x0) & ((v6047 == 1) ? 0x1 : 0x0)))
  t127 = concat(0x0, ((((v5861 == 1) ? 0x1 : 0x0) & ((v6047 == 1) ? 0x1 : 0x0)) & ((v5973 == 1) ? 0x1 : 0x0)))
  t128 = zext<?>(v7392)
  t129 = zext<?>(v7395)
  t130 = (v7595 + v6123)
  t131 = (v7641 + v7633)
  t132 = (v7692 + v5162)
  t133 = (v8089 * v8087)
  t134 = (v8095 >> 0x20)
  t135 = (v8104 >> 0x3c)
  t136 = (v8097 >> (zext<64>(extract<7:0>(v8106)) & 0x3f))
  t137 = (v8113 ^ v8091)
  t138 = (v8122 * v8087)
  t139 = (v8129 ^ v8083)
  t140 = (v8154 * v8133)
  t141 = -(v8156)
  t142 = (v8172 * v8133)
  t143 = (v8178 ^ v8083)
  t144 = (v8180 ^ v8174)
  t145 = (v8194 * v8133)
  t146 = (v8200 - v8196)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2050)
  t155 = extract<55:48>(v2050)
  t156 = extract<47:40>(v2050)
  t157 = extract<39:32>(v2050)
  t158 = extract<31:24>(v2050)
  t159 = extract<23:16>(v2050)
  t160 = extract<15:8>(v2050)
  t161 = extract<63:56>(v2054)
  t162 = extract<55:48>(v2054)
  t163 = extract<47:40>(v2054)
  t164 = extract<39:32>(v2054)
  t165 = extract<31:24>(v2054)
  t166 = extract<23:16>(v2054)
  t167 = extract<15:8>(v2054)
  t168 = extract<63:56>(v2058)
  t169 = extract<55:48>(v2058)
  t170 = extract<47:40>(v2058)
  t171 = extract<39:32>(v2058)
  t172 = extract<31:24>(v2058)
  t173 = extract<23:16>(v2058)
  t174 = extract<15:8>(v2058)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2051)
  t183 = extract<55:48>(v2051)
  t184 = extract<47:40>(v2051)
  t185 = extract<39:32>(v2051)
  t186 = extract<31:24>(v2051)
  t187 = extract<23:16>(v2051)
  t188 = extract<15:8>(v2051)
  t189 = extract<63:56>(v2053)
  t190 = extract<55:48>(v2053)
  t191 = extract<47:40>(v2053)
  t192 = extract<39:32>(v2053)
  t193 = extract<31:24>(v2053)
  t194 = extract<23:16>(v2053)
  t195 = extract<15:8>(v2053)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2403)
  t211 = extract<55:48>(v2403)
  t212 = extract<47:40>(v2403)
  t213 = extract<39:32>(v2403)
  t214 = extract<31:24>(v2403)
  t215 = extract<23:16>(v2403)
  t216 = extract<15:8>(v2403)
  t217 = extract<63:56>(v2059)
  t218 = extract<55:48>(v2059)
  t219 = extract<47:40>(v2059)
  t220 = extract<39:32>(v2059)
  t221 = extract<31:24>(v2059)
  t222 = extract<23:16>(v2059)
  t223 = extract<15:8>(v2059)
  t224 = extract<63:56>(v2049)
  t225 = extract<55:48>(v2049)
  t226 = extract<47:40>(v2049)
  t227 = extract<39:32>(v2049)
  t228 = extract<31:24>(v2049)
  t229 = extract<23:16>(v2049)
  t230 = extract<15:8>(v2049)
  t231 = extract<63:56>(v2805)
  t232 = extract<55:48>(v2805)
  t233 = extract<47:40>(v2805)
  t234 = extract<39:32>(v2805)
  t235 = extract<31:24>(v2805)
  t236 = extract<23:16>(v2805)
  t237 = extract<15:8>(v2805)
  t238 = extract<63:56>(v2818)
  t239 = extract<55:48>(v2818)
  t240 = extract<47:40>(v2818)
  t241 = extract<39:32>(v2818)
  t242 = extract<31:24>(v2818)
  t243 = extract<23:16>(v2818)
  t244 = extract<15:8>(v2818)
  t245 = extract<63:56>(v2936)
  t246 = extract<55:48>(v2936)
  t247 = extract<47:40>(v2936)
  t248 = extract<39:32>(v2936)
  t249 = extract<31:24>(v2936)
  t250 = extract<23:16>(v2936)
  t251 = extract<15:8>(v2936)
  t252 = extract<63:56>(v2949)
  t253 = extract<55:48>(v2949)
  t254 = extract<47:40>(v2949)
  t255 = extract<39:32>(v2949)
  t256 = extract<31:24>(v2949)
  t257 = extract<23:16>(v2949)
  t258 = extract<15:8>(v2949)
  t259 = extract<63:56>(v2975)
  t260 = extract<55:48>(v2975)
  t261 = extract<47:40>(v2975)
  t262 = extract<39:32>(v2975)
  t263 = extract<31:24>(v2975)
  t264 = extract<23:16>(v2975)
  t265 = extract<15:8>(v2975)
  t266 = extract<63:56>(v2990)
  t267 = extract<55:48>(v2990)
  t268 = extract<47:40>(v2990)
  t269 = extract<39:32>(v2990)
  t270 = extract<31:24>(v2990)
  t271 = extract<23:16>(v2990)
  t272 = extract<15:8>(v2990)
  t273 = extract<63:56>(v3003)
  t274 = extract<55:48>(v3003)
  t275 = extract<47:40>(v3003)
  t276 = extract<39:32>(v3003)
  t277 = extract<31:24>(v3003)
  t278 = extract<23:16>(v3003)
  t279 = extract<15:8>(v3003)
  t280 = extract<63:56>(v3016)
  t281 = extract<55:48>(v3016)
  t282 = extract<47:40>(v3016)
  t283 = extract<39:32>(v3016)
  t284 = extract<31:24>(v3016)
  t285 = extract<23:16>(v3016)
  t286 = extract<15:8>(v3016)
  t287 = extract<63:56>(v3055)
  t288 = extract<55:48>(v3055)
  t289 = extract<47:40>(v3055)
  t290 = extract<39:32>(v3055)
  t291 = extract<31:24>(v3055)
  t292 = extract<23:16>(v3055)
  t293 = extract<15:8>(v3055)
  t294 = (v5063 - v5070)
  t295 = extract<63:56>(v5162)
  t296 = extract<55:48>(v5162)
  t297 = extract<47:40>(v5162)
  t298 = extract<39:32>(v5162)
  t299 = extract<31:24>(v5162)
  t300 = extract<23:16>(v5162)
  t301 = extract<15:8>(v5162)
  t302 = (v5846 - v5853)
  t303 = (v5958 - v5965)
  t304 = (v6032 - v6039)
  t305 = ((v6047 == 1) ? 0x1 : 0x0)
  t306 = extract<63:56>(v6123)
  t307 = extract<55:48>(v6123)
  t308 = extract<47:40>(v6123)
  t309 = extract<39:32>(v6123)
  t310 = extract<31:24>(v6123)
  t311 = extract<23:16>(v6123)
  t312 = extract<15:8>(v6123)
  t313 = ((((v5973 == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)) & ((v6047 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v6223)
  t315 = extract<63:56>(v6646)
  t316 = extract<55:48>(v6646)
  t317 = extract<47:40>(v6646)
  t318 = extract<39:32>(v6646)
  t319 = extract<31:24>(v6646)
  t320 = extract<23:16>(v6646)
  t321 = extract<15:8>(v6646)
  t322 = (v6682 - 0x48)
  t323 = (extract<31:0>(v6669) + zext<?>(v6691))
  t324 = extract<63:56>(v6818)
  t325 = extract<55:48>(v6818)
  t326 = extract<47:40>(v6818)
  t327 = extract<39:32>(v6818)
  t328 = extract<31:24>(v6818)
  t329 = extract<23:16>(v6818)
  t330 = extract<15:8>(v6818)
  t331 = extract<63:56>(v6847)
  t332 = extract<55:48>(v6847)
  t333 = extract<47:40>(v6847)
  t334 = extract<39:32>(v6847)
  t335 = extract<31:24>(v6847)
  t336 = extract<23:16>(v6847)
  t337 = extract<15:8>(v6847)
  t338 = extract<31:0>(v6938)
  t339 = (extract<31:0>(v6938) + zext<?>(v6966))
  t340 = (v6929 - v6981)
  t341 = (v6972 - (v6956 + zext<?>(v6990)))
  t342 = extract<31:0>(v7116)
  t343 = (extract<31:0>(v7116) + zext<?>(v7135))
  t344 = (v7102 - v7150)
  t345 = (v7141 - (v7125 + zext<?>(v7159)))
  t346 = extract<63:56>(v7268)
  t347 = extract<55:48>(v7268)
  t348 = extract<47:40>(v7268)
  t349 = extract<39:32>(v7268)
  t350 = extract<31:24>(v7268)
  t351 = extract<23:16>(v7268)
  t352 = extract<15:8>(v7268)
  t353 = ((((v5861 == 1) ? 0x1 : 0x0) & ((v6047 == 1) ? 0x1 : 0x0)) & ((v5973 == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v7391)
  t355 = (v7392 | 0x63d12b0f)
  t356 = extract<63:56>(v7961)
  t357 = extract<55:48>(v7961)
  t358 = extract<47:40>(v7961)
  t359 = extract<39:32>(v7961)
  t360 = extract<31:24>(v7961)
  t361 = extract<23:16>(v7961)
  t362 = extract<15:8>(v7961)
  t363 = extract<63:56>(v7969)
  t364 = extract<55:48>(v7969)
  t365 = extract<47:40>(v7969)
  t366 = extract<39:32>(v7969)
  t367 = extract<31:24>(v7969)
  t368 = extract<23:16>(v7969)
  t369 = extract<15:8>(v7969)
  t370 = extract<63:56>(v8001)
  t371 = extract<55:48>(v8001)
  t372 = extract<47:40>(v8001)
  t373 = extract<39:32>(v8001)
  t374 = extract<31:24>(v8001)
  t375 = extract<23:16>(v8001)
  t376 = extract<15:8>(v8001)
  t377 = extract<63:56>(v7999)
  t378 = extract<55:48>(v7999)
  t379 = extract<47:40>(v7999)
  t380 = extract<39:32>(v7999)
  t381 = extract<31:24>(v7999)
  t382 = extract<23:16>(v7999)
  t383 = extract<15:8>(v7999)
  t384 = extract<7:0>(v8147)
  t385 = (0x2 * extract<7:0>(v8147))
  t386 = (0x3 * extract<7:0>(v8147))
  t387 = (0x4 * extract<7:0>(v8147))
  t388 = (0x5 * extract<7:0>(v8147))
  t389 = (0x6 * extract<7:0>(v8147))
  t390 = (0x7 * extract<7:0>(v8147))
  t391 = (0x8 * extract<7:0>(v8147))
  t392 = (0x9 * extract<7:0>(v8147))
  t393 = (0xa * extract<7:0>(v8147))
  t394 = (0xb * extract<7:0>(v8147))
  t395 = (0xc * extract<7:0>(v8147))
  t396 = (0xd * extract<7:0>(v8147))
  t397 = (0xe * extract<7:0>(v8147))
  t398 = (0xf * extract<7:0>(v8147))
  t399 = (0x10 * extract<7:0>(v8147))
  t400 = (0x11 * extract<7:0>(v8147))
  t401 = (0x12 * extract<7:0>(v8147))
  t402 = (0x13 * extract<7:0>(v8147))
  t403 = (0x14 * extract<7:0>(v8147))
  t404 = (0x15 * extract<7:0>(v8147))
  t405 = (0x16 * extract<7:0>(v8147))
  t406 = (0x17 * extract<7:0>(v8147))
  t407 = (0x18 * extract<7:0>(v8147))
  t408 = (0x19 * extract<7:0>(v8147))
  t409 = (0x1a * extract<7:0>(v8147))
  t410 = (0x1b * extract<7:0>(v8147))
  t411 = (0x1c * extract<7:0>(v8147))
  t412 = (0x1d * extract<7:0>(v8147))
  t413 = (0x1e * extract<7:0>(v8147))
  t414 = (0x1f * extract<7:0>(v8147))
  t415 = (0x20 * extract<7:0>(v8147))
  t416 = (0x21 * extract<7:0>(v8147))
  t417 = (0x22 * extract<7:0>(v8147))
  t418 = (0x23 * extract<7:0>(v8147))
  t419 = (0x24 * extract<7:0>(v8147))
  t420 = (0x25 * extract<7:0>(v8147))
  t421 = (0x26 * extract<7:0>(v8147))
  t422 = (0x27 * extract<7:0>(v8147))
  t423 = (0x28 * extract<7:0>(v8147))
  t424 = (0x29 * extract<7:0>(v8147))
  t425 = (0x2a * extract<7:0>(v8147))
  t426 = (0x2b * extract<7:0>(v8147))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14217727b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e48548: mov rbp, rsp
    rbp = v2770;

    // 0x140e48552: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e4855d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e48569: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e4857b: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140e48583: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140e4859d: mov rsi, rcx
    rsi = v2865;

    // 0x140e485a7: mov rax, rbx
    rax = v2844;

    // 0x140e485d6: mov r9, rsi
    r9 = v2867;

    // 0x140e485e7: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x140e485f0: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140e485ff: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140e4860e: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x140e4861d: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140e48625: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x140e48634: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x140e48643: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140e48670: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x140e4875b: mov r10, rdi
    r10 = v2846;

    // 0x140e48761: mov rdi, rdx
    rdi = v3315;

    // 0x140e48764: mov rax, rcx
    rax = v2869;

    // 0x140e4876a: mov rdx, rax
    rdx = v3321;

    // 0x140e48781: mov r15, rdi
    r15 = v3317;

    // 0x140e48794: sub rdx, rsi
    rdx = v3364;

    // 0x140e487a7: add r14, rsi
    r14 = v3390;

    // 0x140e487ae: add r14, rdi
    r14 = v3398;

    // 0x140e487ea: sub rax, rdx
    rax = v3480;

    // 0x140e487fd: add rdi, rdx
    rdi = v3506;

    // 0x140e48804: add rdi, rsi
    rdi = v3514;

    // 0x140e4881b: mov rax, rcx
    rax = v3554;

    // 0x140e48841: mov r8, rsi
    r8 = v3599;

    // 0x140e48862: mov rax, rsi
    rax = v3631;

    // 0x140e48865: or rax, r9
    rax = v3644;

    // 0x140e4886c: imul rax, rdx
    rax = v3574;

    // 0x140e488c7: add rsi, rax
    rsi = v3738;

    // 0x140e488d4: mov r12, r10
    r12 = v3313;

    // 0x140e488fe: sub rax, rcx
    rax = v3828;

    // 0x140e48911: add rsi, rcx
    rsi = v3854;

    // 0x140e48918: add rsi, rdx
    rsi = v3862;

    // 0x140e48924: mov rbx, r11
    rbx = v2988;

    // 0x140e48927: mov r13, r11
    r13 = v2988;

    // 0x140e4892d: mov rax, r11
    rax = v2988;

    // 0x140e4893e: mov rcx, r9
    rcx = v3922;

    // 0x140e4894c: mov rdx, r11
    rdx = v3935;

    // 0x140e4895a: add rdx, r15
    rdx = v3948;

    // 0x140e48961: add rcx, rdx
    rcx = v3952;

    // 0x140e4897b: mov r10, rsi
    r10 = v3960;

    // 0x140e48984: add rsi, rsi
    rsi = v3996;

    // 0x140e48987: mov r14, rcx
    r14 = v3970;

    // 0x140e4898a: sub rcx, rsi
    rcx = v3970;

    // 0x140e489d1: mov rax, rbx
    rax = v3895;

    // 0x140e489d4: mov r13, rbx
    r13 = v3895;

    // 0x140e489e7: mov r11, rdi
    r11 = v3987;

    // 0x140e48a35: mov rax, qword ptr [rbp - 0xa0]
    rax = v2962;

    // 0x140e48a3f: mov rcx, r11
    rcx = v4264;

    // 0x140e48a5f: mov rbx, r12
    rbx = v3788;

    // 0x140e48a65: mov r15, qword ptr [rbp - 0x10]
    r15 = v3599;

    // 0x140e48a6d: sub rcx, rdx
    rcx = v4323;

    // 0x140e48a7d: add rdx, rax
    rdx = v4284;

    // 0x140e48a8d: mov r12, qword ptr [rbp - 0x60]
    r12 = v2917;

    // 0x140e48a95: add rax, rsi
    rax = v4365;

    // 0x140e48aa9: mov r9, qword ptr [rbp - 0x80]
    r9 = v2831;

    // 0x140e48aad: mov rdx, r9
    rdx = v4400;

    // 0x140e48ab7: mov rcx, rdx
    rcx = v4411;

    // 0x140e48abe: mov rdi, rdx
    rdi = v4411;

    // 0x140e48ad5: mov r8, r9
    r8 = v4400;

    // 0x140e48adf: mov rcx, r8
    rcx = v4458;

    // 0x140e48ae6: mov rdx, r8
    rdx = v4458;

    // 0x140e48b08: mov r8, r9
    r8 = v4400;

    // 0x140e48b0b: mov r10, r9
    r10 = v4400;

    // 0x140e48b15: mov rcx, r8
    rcx = v4522;

    // 0x140e48b1c: mov r9, r8
    r9 = v4522;

    // 0x140e48b54: mov r8, r10
    r8 = v4513;

    // 0x140e48b5e: mov rcx, r8
    rcx = v4599;

    // 0x140e48b65: mov r9, r8
    r9 = v4599;

    // 0x140e48b98: mov r8, r10
    r8 = v4513;

    // 0x140e48ba2: mov rcx, r8
    rcx = v4682;

    // 0x140e48ba9: mov r9, r8
    r9 = v4682;

    // 0x140e48bd4: mov r11, rcx
    r11 = v4743;

    // 0x140e48be8: mov r10, qword ptr [rbp - 0x88]
    r10 = v3055;

    // 0x140e48bef: mov rdi, r10
    rdi = v4765;

    // 0x140e48bf2: xor rdi, rdx
    rdi = t1;

    // 0x140e48bf5: imul rdi, rdx
    rdi = t2;

    // 0x140e48bf9: mov rcx, rdi
    rcx = v4776;

    // 0x140e48bfc: shr rcx, 0x3c
    rcx = t3;

    // 0x140e48c00: mov rax, rdi
    rax = v4776;

    // 0x140e48c03: shr rax, 0x20
    rax = t4;

    // 0x140e48c07: shr rax, cl
    rax = t5;

    // 0x140e48c0a: xor rax, rdi
    rax = t6;

    // 0x140e48c17: mov r9, r10
    r9 = v4765;

    // 0x140e48c1a: xor r9, r8
    r9 = t7;

    // 0x140e48c1d: imul r9, r8
    r9 = t8;

    // 0x140e48c21: mov rcx, r9
    rcx = v4823;

    // 0x140e48c24: shr rcx, 0x3c
    rcx = t9;

    // 0x140e48c28: mov rdi, r9
    rdi = v4823;

    // 0x140e48c2b: shr rdi, 0x20
    rdi = t10;

    // 0x140e48c2f: shr rdi, cl
    rdi = t11;

    // 0x140e48c32: imul rax, rdx
    rax = t12;

    // 0x140e48c36: xor rdi, r9
    rdi = t13;

    // 0x140e48c39: imul rdi, r8
    rdi = t14;

    // 0x140e48c3d: xor rax, rdi
    rax = t15;

    // 0x140e48c4a: mov r8, r10
    r8 = v4765;

    // 0x140e48c4d: xor r8, rdx
    r8 = t16;

    // 0x140e48c50: imul r8, rdx
    r8 = t17;

    // 0x140e48c54: mov rcx, r8
    rcx = v4885;

    // 0x140e48c57: shr rcx, 0x3c
    rcx = t18;

    // 0x140e48c5b: mov r9, r8
    r9 = v4885;

    // 0x140e48c5e: shr r9, 0x20
    r9 = t19;

    // 0x140e48c62: shr r9, cl
    r9 = t20;

    // 0x140e48c6f: xor rcx, rax
    rcx = t21;

    // 0x140e48c72: xor r9, r8
    r9 = t22;

    // 0x140e48c75: imul r9, rdx
    r9 = t23;

    // 0x140e48c79: xor r9, rdi
    r9 = t24;

    // 0x140e48c86: xor rax, r9
    rax = t25;

    // 0x140e48c8d: mov r14, qword ptr [rbp - 0x20]
    r14 = v3353;

    // 0x140e48c94: mov r11, rbx
    r11 = v4321;

    // 0x140e48ca4: sub r8, rsi
    r8 = v4967;

    // 0x140e48cb2: or rax, rcx
    rax = t26;

    // 0x140e48cb5: sete al
    rax = t27;

    // 0x140e48cc2: mov r9, r10
    r9 = v4765;

    // 0x140e48cc5: mov rbx, r10
    rbx = v4765;

    // 0x140e48cc8: xor r9, rdx
    r9 = t28;

    // 0x140e48ccb: imul r9, rdx
    r9 = t29;

    // 0x140e48ccf: mov rcx, r9
    rcx = v5016;

    // 0x140e48cd2: shr rcx, 0x3c
    rcx = t30;

    // 0x140e48cd6: mov r10, r9
    r10 = v5016;

    // 0x140e48cd9: shr r10, 0x20
    r10 = t31;

    // 0x140e48cdd: shr r10, cl
    r10 = t32;

    // 0x140e48ce0: and al, r14b
    rax = t33;

    // 0x140e48ce3: xor r10, r9
    r10 = t34;

    // 0x140e48ce6: imul r10, rdx
    r10 = t35;

    // 0x140e48cea: xor r10, rdi
    r10 = t36;

    // 0x140e48cfc: sete dl
    rdx = t37;

    // 0x140e48cff: mov r10, rdx
    r10 = v5087;

    // 0x140e48d0c: mov r9, rbx
    r9 = v5007;

    // 0x140e48d0f: xor r9, rdx
    r9 = t38;

    // 0x140e48d12: imul r9, rdx
    r9 = t39;

    // 0x140e48d16: mov rcx, r9
    rcx = v5102;

    // 0x140e48d19: shr rcx, 0x3c
    rcx = t40;

    // 0x140e48d1d: mov rbx, r9
    rbx = v5102;

    // 0x140e48d20: shr rbx, 0x20
    rbx = t41;

    // 0x140e48d24: shr rbx, cl
    rbx = t42;

    // 0x140e48d31: xor rbx, r9
    rbx = t43;

    // 0x140e48d34: imul rbx, rdx
    rbx = t44;

    // 0x140e48d38: xor rbx, rdi
    rbx = t45;

    // 0x140e48d42: add r8, rsi
    r8 = v4950;

    // 0x140e48d45: mov rax, rbx
    rax = v5162;

    // 0x140e48d48: sub rax, r8
    rax = v5188;

    // 0x140e48d55: add r14, rax
    r14 = t46;

    // 0x140e48d5c: add r14, r8
    r14 = v5180;

    // 0x140e48d69: mov rdi, r13
    rdi = v4110;

    // 0x140e48d6c: xor rdi, rsi
    rdi = v5220;

    // 0x140e48d73: mov rcx, rdi
    rcx = v5231;

    // 0x140e48d7a: mov rax, rdi
    rax = v5231;

    // 0x140e48d81: shr rax, cl
    rax = v5246;

    // 0x140e48d8e: mov r10, r13
    r10 = v4110;

    // 0x140e48d91: xor r10, r8
    r10 = v5260;

    // 0x140e48d98: mov rcx, r10
    rcx = v5271;

    // 0x140e48d9f: mov rdx, r10
    rdx = v5271;

    // 0x140e48dd1: mov rdi, r13
    rdi = v4110;

    // 0x140e48dd4: xor rdi, rax
    rdi = v5338;

    // 0x140e48ddb: mov rcx, rdi
    rcx = v5349;

    // 0x140e48de2: mov r8, rdi
    r8 = v5349;

    // 0x140e48e0a: mov r9, r15
    r9 = v4331;

    // 0x140e48e1a: sub rdi, r14
    rdi = v5427;

    // 0x140e48e28: mov r10, rdi
    r10 = v5450;

    // 0x140e48e3b: mov rdi, r13
    rdi = v4110;

    // 0x140e48e45: xor rdi, rsi
    rdi = v5465;

    // 0x140e48e4c: mov rcx, rdi
    rcx = v5487;

    // 0x140e48e53: mov r8, rdi
    r8 = v5487;

    // 0x140e48e7d: mov r9, rsi
    r9 = v5558;

    // 0x140e48e8a: mov rdi, r13
    rdi = v4110;

    // 0x140e48e8d: xor rdi, rsi
    rdi = v5562;

    // 0x140e48e94: mov rcx, rdi
    rcx = v5573;

    // 0x140e48e9b: mov r8, rdi
    r8 = v5573;

    // 0x140e48eab: mov rax, r9
    rax = v5604;

    // 0x140e48ec3: mov rdx, r8
    rdx = v5635;

    // 0x140e48ec6: sub rdx, r14
    rdx = v5653;

    // 0x140e48ed0: sub rdx, r10
    rdx = v5655;

    // 0x140e48edd: mov r13, qword ptr [rbp - 0x48]
    r13 = v2936;

    // 0x140e48ee1: mov rdi, r13
    rdi = v5684;

    // 0x140e48ee4: xor rdi, rsi
    rdi = t47;

    // 0x140e48ee7: imul rdi, rsi
    rdi = t48;

    // 0x140e48eeb: mov rcx, rdi
    rcx = v5695;

    // 0x140e48eee: shr rcx, 0x3c
    rcx = t49;

    // 0x140e48ef2: mov r8, rdi
    r8 = v5695;

    // 0x140e48ef5: shr r8, 0x20
    r8 = t50;

    // 0x140e48ef9: shr r8, cl
    r8 = t51;

    // 0x140e48f09: xor r8, rdi
    r8 = t52;

    // 0x140e48f0c: imul r8, rsi
    r8 = t53;

    // 0x140e48f1a: mov rsi, r13
    rsi = v5684;

    // 0x140e48f1d: xor rsi, rdx
    rsi = t54;

    // 0x140e48f20: imul rsi, rdx
    rsi = t55;

    // 0x140e48f24: mov rcx, rsi
    rcx = v5756;

    // 0x140e48f27: shr rcx, 0x3c
    rcx = t56;

    // 0x140e48f2b: mov rdi, rsi
    rdi = v5756;

    // 0x140e48f2e: shr rdi, 0x20
    rdi = t57;

    // 0x140e48f32: shr rdi, cl
    rdi = t58;

    // 0x140e48f35: xor rdi, rsi
    rdi = t59;

    // 0x140e48f38: imul rdi, rdx
    rdi = t60;

    // 0x140e48f4a: add rdx, r14
    rdx = v5212;

    // 0x140e48f57: sub rsi, rdx
    rsi = v5819;

    // 0x140e48f65: xor rdi, r8
    rdi = t61;

    // 0x140e48f7f: mov rax, qword ptr [rbp - 0x18]
    rax = v3410;

    // 0x140e48f91: mov rax, qword ptr [rbp - 0x40]
    rax = v3526;

    // 0x140e48fab: mov rax, r13
    rax = v5684;

    // 0x140e48fae: xor rax, r11
    rax = t62;

    // 0x140e48fb1: imul rax, r11
    rax = t63;

    // 0x140e48fb5: mov rcx, rax
    rcx = v5901;

    // 0x140e48fb8: shr rcx, 0x3c
    rcx = t64;

    // 0x140e48fbc: mov rbx, rax
    rbx = v5901;

    // 0x140e48fbf: shr rbx, 0x20
    rbx = t65;

    // 0x140e48fc3: shr rbx, cl
    rbx = t66;

    // 0x140e48fd0: mov r12, qword ptr [rbp - 0x30]
    r12 = v3687;

    // 0x140e48fd4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3717;

    // 0x140e48fdc: xor rbx, rax
    rbx = t67;

    // 0x140e48fdf: imul rbx, r11
    rbx = t68;

    // 0x140e48fe3: xor rbx, r8
    rbx = t69;

    // 0x140e48ff3: sete r12b
    r12 = t70;

    // 0x140e49005: mov r11, r13
    r11 = v5684;

    // 0x140e49008: xor r11, rax
    r11 = t71;

    // 0x140e4900b: imul r11, rax
    r11 = t72;

    // 0x140e4900f: mov rcx, r11
    rcx = v5992;

    // 0x140e49012: shr rcx, 0x3c
    rcx = t73;

    // 0x140e49016: mov rbx, r11
    rbx = v5992;

    // 0x140e49019: shr rbx, 0x20
    rbx = t74;

    // 0x140e4901d: shr rbx, cl
    rbx = t75;

    // 0x140e49020: xor rbx, r11
    rbx = t76;

    // 0x140e49023: imul rbx, rax
    rbx = t77;

    // 0x140e49027: xor rbx, r8
    rbx = t78;

    // 0x140e49037: sete r10b
    r10 = t79;

    // 0x140e49049: mov r11, r13
    r11 = v5684;

    // 0x140e4904c: xor r11, rdi
    r11 = t80;

    // 0x140e4904f: imul r11, rdi
    r11 = t81;

    // 0x140e49053: mov rcx, r11
    rcx = v6066;

    // 0x140e49056: shr rcx, 0x3c
    rcx = t82;

    // 0x140e4905a: mov rax, r11
    rax = v6066;

    // 0x140e4905d: shr rax, 0x20
    rax = t83;

    // 0x140e49061: shr rax, cl
    rax = t84;

    // 0x140e4906e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3874;

    // 0x140e49072: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4379;

    // 0x140e4907d: xor rax, r11
    rax = t85;

    // 0x140e49080: imul rax, rdi
    rax = t86;

    // 0x140e49084: xor rax, r8
    rax = t87;

    // 0x140e4908b: sub rax, r14
    rax = v6123;

    // 0x140e4908e: sub rax, qword ptr [rbp - 0xb0]
    rax = v6141;

    // 0x140e49095: sub rax, r9
    rax = v6149;

    // 0x140e49098: sub rax, rsi
    rax = v6157;

    // 0x140e490a5: add rcx, rax
    rcx = t88;

    // 0x140e490a8: add rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x140e490af: add rdx, rsi
    rdx = v6183;

    // 0x140e490bf: and r12b, byte ptr [rbp - 0x18]
    r12 = t89;

    // 0x140e490c3: and r12b, r10b
    r12 = t90;

    // 0x140e490c6: movzx r13d, r12b
    r13 = t91;

    // 0x140e490d2: add rsi, rcx
    rsi = v6201;

    // 0x140e490d5: mov rdi, rsi
    rdi = v6238;

    // 0x140e490dc: mov r8, qword ptr [rbp - 0x70]
    r8 = v4958;

    // 0x140e490e9: mov rdx, r15
    rdx = v5867;

    // 0x140e490ef: mov rax, qword ptr [rbp - 0xf0]
    rax = v2805;

    // 0x140e490f6: sub rax, rdx
    rax = v6287;

    // 0x140e490f9: mov r12, qword ptr [rbp - 0x58]
    r12 = v4977;

    // 0x140e490fd: or r12, qword ptr [rbp - 0x20]
    r12 = v5133;

    // 0x140e49105: or r12, qword ptr [rbp - 0x90]
    r12 = v4743;

    // 0x140e4910c: mov rsi, rax
    rsi = v6289;

    // 0x140e49113: add rdx, rsi
    rdx = v6326;

    // 0x140e49116: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2990;

    // 0x140e4911d: sub r9, rdx
    r9 = v6338;

    // 0x140e49120: mov r11, qword ptr [rbp - 0x78]
    r11 = v5437;

    // 0x140e49131: mov r8, r15
    r8 = v5867;

    // 0x140e49137: add rsi, r9
    rsi = v6350;

    // 0x140e4913a: sub rax, rsi
    rax = v6289;

    // 0x140e4914b: sub r8, rdx
    r8 = v6373;

    // 0x140e4914e: sub rcx, rdx
    rcx = v6398;

    // 0x140e49151: add rdx, r9
    rdx = v6350;

    // 0x140e49154: sub r8, r9
    r8 = v6402;

    // 0x140e49157: sub rcx, r9
    rcx = v6410;

    // 0x140e4915a: mov r9, qword ptr [rbp - 0x10]
    r9 = v5604;

    // 0x140e49162: add rdx, rax
    rdx = v6444;

    // 0x140e49165: sub r8, rax
    r8 = v6426;

    // 0x140e49168: sub rcx, rax
    rcx = v6434;

    // 0x140e4916b: mov r10, qword ptr [rbp - 0x68]
    r10 = v5829;

    // 0x140e49173: add rdx, r8
    rdx = v6474;

    // 0x140e49176: sub rcx, r8
    rcx = v6464;

    // 0x140e4917d: add rcx, rdx
    rcx = v6478;

    // 0x140e49180: mov r14, qword ptr [rbp - 0x98]
    r14 = v2673;

    // 0x140e4918e: mov rax, qword ptr [rbp - 0x50]
    rax = v2818;

    // 0x140e49192: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3003;

    // 0x140e49199: sub rax, rsi
    rax = t92;

    // 0x140e4919c: mov rcx, r12
    rcx = v6317;

    // 0x140e491a3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3717;

    // 0x140e491a7: sub rdx, rsi
    rdx = t93;

    // 0x140e491aa: sub rdx, rcx
    rdx = v6550;

    // 0x140e491b1: add rdx, rcx
    rdx = v6544;

    // 0x140e491b4: add rsi, rdx
    rsi = v6532;

    // 0x140e491b7: sub rax, rdx
    rax = v6534;

    // 0x140e491be: add rsi, rax
    rsi = v6578;

    // 0x140e491c1: add rax, rdx
    rax = v6570;

    // 0x140e491c4: mov rcx, r13
    rcx = v6227;

    // 0x140e491c7: or rcx, r10
    rcx = v6472;

    // 0x140e491d5: add rax, rsi
    rax = v6598;

    // 0x140e491dc: mov rax, qword ptr [rbp - 0x100]
    rax = v2949;

    // 0x140e491e3: mov rsi, rax
    rsi = v6665;

    // 0x140e491e6: shr rsi, 0x25
    rsi = t94;

    // 0x140e491ea: lea r8, [rax + 0x48]
    r8 = t95;

    // 0x140e491ee: mov rcx, rax
    rcx = v6665;

    // 0x140e491fb: and r8, rdx
    r8 = t96;

    // 0x140e49202: adc esi, 0
    rsi = t97;

    // 0x140e49205: shl rsi, 0x25
    rsi = t98;

    // 0x140e49209: or rsi, r8
    rsi = t99;

    // 0x140e4920c: mov rax, qword ptr [rbp - 0x80]
    rax = v2831;

    // 0x140e49210: sub rax, rsi
    rax = t100;

    // 0x140e49213: mov r8, r11
    r8 = v6348;

    // 0x140e49216: or r8, r9
    r8 = v6442;

    // 0x140e49219: or r8, r12
    r8 = v6317;

    // 0x140e49220: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2892;

    // 0x140e49227: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2844;

    // 0x140e49231: sub rdi, rsi
    rdi = t101;

    // 0x140e49234: add rsi, r8
    rsi = v6713;

    // 0x140e49237: sub rdi, r8
    rdi = v6762;

    // 0x140e4923a: sub rax, r8
    rax = v6722;

    // 0x140e49241: add rsi, rdi
    rsi = v6770;

    // 0x140e49244: sub rax, rdi
    rax = v6786;

    // 0x140e4924b: add rax, rsi
    rax = v6798;

    // 0x140e4925c: imul rsi, rcx
    rsi = t102;

    // 0x140e49264: add rsi, rcx
    rsi = v6678;

    // 0x140e49280: add rsi, r9
    rsi = v6752;

    // 0x140e4928a: mov r9, r15
    r9 = v5867;

    // 0x140e4928d: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3016;

    // 0x140e49294: or r9, rdi
    r9 = v6897;

    // 0x140e49297: lea r8, [r15 + rdi]
    r8 = v6897;

    // 0x140e4929b: mov rsi, r8
    rsi = v6906;

    // 0x140e4929e: sub rsi, r9
    rsi = t103;

    // 0x140e492a1: mov r9, r15
    r9 = v5867;

    // 0x140e492a7: mov r10, r8
    r10 = v6906;

    // 0x140e492aa: and r10, rdx
    r10 = t104;

    // 0x140e492ad: mov rbx, rdi
    rbx = v6897;

    // 0x140e492b0: shr rbx, 0x25
    rbx = t105;

    // 0x140e492b4: mov r14, r15
    r14 = v5867;

    // 0x140e492be: or eax, ebx
    rax = t106;

    // 0x140e492c3: adc r14d, ebx
    r14 = t107;

    // 0x140e492c6: and rdx, rsi
    rdx = t108;

    // 0x140e492cc: sbb r14d, eax
    r14 = t109;

    // 0x140e492cf: shl r14, 0x25
    r14 = t110;

    // 0x140e492d3: or r14, rdx
    r14 = t111;

    // 0x140e492d6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2975;

    // 0x140e492dd: sub rcx, r14
    rcx = t112;

    // 0x140e492e0: mov rax, rcx
    rax = v7021;

    // 0x140e492e7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3717;

    // 0x140e492eb: sub rdx, r14
    rdx = t113;

    // 0x140e492ee: lea r10, [rax + r14]
    r10 = v7012;

    // 0x140e492f2: sub rdx, rax
    rdx = v7037;

    // 0x140e492f9: add rax, rdx
    rax = v7055;

    // 0x140e492fc: sub rcx, rax
    rcx = v7021;

    // 0x140e492ff: mov r11, qword ptr [rbp - 0x10]
    r11 = v5604;

    // 0x140e49307: lea r9, [r10 + rdx]
    r9 = v7045;

    // 0x140e4930b: add r9, rcx
    r9 = v7081;

    // 0x140e49318: mov rbx, r15
    rbx = v5867;

    // 0x140e4931e: and r8, rax
    r8 = t114;

    // 0x140e49325: shr rdi, 0x2a
    rdi = t115;

    // 0x140e4932c: or r14d, edi
    r14 = t116;

    // 0x140e49332: adc r15d, edi
    r15 = t117;

    // 0x140e49335: and rsi, rax
    rsi = t118;

    // 0x140e4933b: sbb r15d, r14d
    r15 = t119;

    // 0x140e4933e: shl r15, 0x2a
    r15 = t120;

    // 0x140e49342: or r15, rsi
    r15 = t121;

    // 0x140e4934f: imul rax, r15
    rax = t122;

    // 0x140e49353: sub r15, r10
    r15 = t123;

    // 0x140e49356: sub rax, r10
    rax = t124;

    // 0x140e49359: sub r15, rdx
    r15 = v7194;

    // 0x140e4935c: sub rax, rdx
    rax = v7202;

    // 0x140e4935f: sub r15, rcx
    r15 = v7210;

    // 0x140e49362: sub rax, rcx
    rax = v7218;

    // 0x140e49365: mov r14, qword ptr [rbp - 0x68]
    r14 = v5829;

    // 0x140e4936d: add r9, r15
    r9 = v7083;

    // 0x140e49370: sub rax, r15
    rax = v7234;

    // 0x140e49377: add rax, r9
    rax = v7248;

    // 0x140e4937a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2673;

    // 0x140e49388: mov r10, qword ptr [rbp - 0x70]
    r10 = v4958;

    // 0x140e49397: or rax, qword ptr [rbp - 0x108]
    rax = v3631;

    // 0x140e4939e: or rax, r11
    rax = v7304;

    // 0x140e493a1: mov r15, qword ptr [rbp - 0x50]
    r15 = v6616;

    // 0x140e493a5: or rax, r15
    rax = v7311;

    // 0x140e493a8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4110;

    // 0x140e493af: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4264;

    // 0x140e493b9: imul rdx, rax
    rdx = v7331;

    // 0x140e493c0: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3042;

    // 0x140e493c7: mov r8, qword ptr [rbp - 0x128]
    r8 = v3117;

    // 0x140e493ce: sub r8, rdi
    r8 = v7353;

    // 0x140e493d1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3029;

    // 0x140e493d8: mov r9, qword ptr [rbp - 0x130]
    r9 = v3138;

    // 0x140e493df: sbb r9, rsi
    r9 = v7365;

    // 0x140e493e2: mov al, byte ptr [rbp - 0x18]
    rax = t125;

    // 0x140e493e5: and al, byte ptr [rbp - 1]
    rax = t126;

    // 0x140e493e8: and al, byte ptr [rbp - 0x30]
    rax = t127;

    // 0x140e493eb: movzx eax, al
    rax = t128;

    // 0x140e493ee: or eax, r10d
    rax = t129;

    // 0x140e493fc: add r8, rdi
    r8 = v7351;

    // 0x140e49417: mov rax, qword ptr [rbp - 0x88]
    rax = v3055;

    // 0x140e4941e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5873;

    // 0x140e49422: sub rax, rdx
    rax = v7467;

    // 0x140e49429: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3717;

    // 0x140e4942d: sub rcx, rdx
    rcx = v7483;

    // 0x140e49430: sub rcx, r12
    rcx = v7485;

    // 0x140e49433: mov r8, qword ptr [rbp - 0x78]
    r8 = v5437;

    // 0x140e4943b: add rcx, r12
    rcx = v7479;

    // 0x140e4943e: add rdx, rcx
    rdx = v7507;

    // 0x140e49441: sub rax, rcx
    rax = v7471;

    // 0x140e49448: add rdx, rax
    rdx = v7531;

    // 0x140e4944b: add rax, rcx
    rax = v7507;

    // 0x140e49455: add rax, rdx
    rax = v7535;

    // 0x140e4946c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x140e49473: mov rcx, rdi
    rcx = v7591;

    // 0x140e4948d: add rcx, qword ptr [rbp - 0x38]
    rcx = t130;

    // 0x140e49495: sub rcx, rdx
    rcx = v7621;

    // 0x140e494a2: add rsi, rcx
    rsi = t131;

    // 0x140e494a5: add rdx, rax
    rdx = v7584;

    // 0x140e494b9: add rax, rsi
    rax = v7661;

    // 0x140e494cd: add rax, qword ptr [rbp - 0xd0]
    rax = t132;

    // 0x140e494d9: mov rdx, rdi
    rdx = v7591;

    // 0x140e494dc: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2962;

    // 0x140e494f3: add rcx, rax
    rcx = v7720;

    // 0x140e49507: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4743;

    // 0x140e4952a: add rdx, rcx
    rdx = v7761;

    // 0x140e49532: sub rcx, rdx
    rcx = v7757;

    // 0x140e4953f: add rsi, rcx
    rsi = v7783;

    // 0x140e49546: sub rcx, rsi
    rcx = v7775;

    // 0x140e49553: lea r8, [rcx + rdi]
    r8 = v7805;

    // 0x140e4955b: sub rcx, r8
    rcx = v7797;

    // 0x140e49568: add r9, rcx
    r9 = v7821;

    // 0x140e4956f: sub rcx, r9
    rcx = v7813;

    // 0x140e49572: add rcx, rdi
    rcx = v7805;

    // 0x140e49579: add rax, r10
    rax = v7708;

    // 0x140e4957c: add rax, rdx
    rax = v7855;

    // 0x140e4957f: add rax, rsi
    rax = v7863;

    // 0x140e49582: add rax, r8
    rax = v7871;

    // 0x140e49585: add rax, r9
    rax = v7879;

    // 0x140e49588: add rax, rcx
    rax = v7887;

    // 0x140e4959c: mov r12, rbx
    r12 = v7276;

    // 0x140e495a6: pop rbp
    rbp = v2057;

    // 0x140477a54: mov rsp, r12
    rsp = v7921;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6498;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6646;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6818;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6847;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7268;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7343;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7563;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7955;

    // 0x14014ff7b: mov rax, rcx
    rax = v7949;

    // 0x14014ff88: mov r10, rsi
    r10 = v8083;

    // 0x14014ff8b: imul r10, r8
    r10 = t133;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8091;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t134;

    // 0x14014ff96: mov rcx, r10
    rcx = v8091;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t135;

    // 0x14014ff9d: shr rbx, cl
    rbx = t136;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8005;

    // 0x14014ffa3: xor rbx, r10
    rbx = t137;

    // 0x14014ffa6: imul rbx, r8
    rbx = t138;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t139;

    // 0x14014ffb1: or rax, r9
    rax = v7979;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t140;

    // 0x14014ffc9: neg rcx
    rcx = t141;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t142;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t143;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t144;

    // 0x14014fff8: imul rdx, rbx
    rdx = t145;

    // 0x140150003: sub r9, rdx
    r9 = t146;

    // 0x140150006: mov rdx, rax
    rdx = v8147;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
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
    *(uint8_t*)0x7fff001fee77 = t154;
    *(uint8_t*)0x7fff001fee76 = t155;
    *(uint8_t*)0x7fff001fee75 = t156;
    *(uint8_t*)0x7fff001fee74 = t157;
    *(uint8_t*)0x7fff001fee73 = t158;
    *(uint8_t*)0x7fff001fee72 = t159;
    *(uint8_t*)0x7fff001fee71 = t160;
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
    *(uint8_t*)0x7fff001fee97 = t161;
    *(uint8_t*)0x7fff001fee96 = t162;
    *(uint8_t*)0x7fff001fee95 = t163;
    *(uint8_t*)0x7fff001fee94 = t164;
    *(uint8_t*)0x7fff001fee93 = t165;
    *(uint8_t*)0x7fff001fee92 = t166;
    *(uint8_t*)0x7fff001fee91 = t167;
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
    *(uint8_t*)0x7fff001feecf = t168;
    *(uint8_t*)0x7fff001feece = t169;
    *(uint8_t*)0x7fff001feecd = t170;
    *(uint8_t*)0x7fff001feecc = t171;
    *(uint8_t*)0x7fff001feecb = t172;
    *(uint8_t*)0x7fff001feeca = t173;
    *(uint8_t*)0x7fff001feec9 = t174;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001fef2f = t182;
    *(uint8_t*)0x7fff001fef2e = t183;
    *(uint8_t*)0x7fff001fef2d = t184;
    *(uint8_t*)0x7fff001fef2c = t185;
    *(uint8_t*)0x7fff001fef2b = t186;
    *(uint8_t*)0x7fff001fef2a = t187;
    *(uint8_t*)0x7fff001fef29 = t188;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t189;
    *(uint8_t*)0x7fff001fef3e = t190;
    *(uint8_t*)0x7fff001fef3d = t191;
    *(uint8_t*)0x7fff001fef3c = t192;
    *(uint8_t*)0x7fff001fef3b = t193;
    *(uint8_t*)0x7fff001fef3a = t194;
    *(uint8_t*)0x7fff001fef39 = t195;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t196;
    *(uint8_t*)0x7fff001fef46 = t197;
    *(uint8_t*)0x7fff001fef45 = t198;
    *(uint8_t*)0x7fff001fef44 = t199;
    *(uint8_t*)0x7fff001fef43 = t200;
    *(uint8_t*)0x7fff001fef42 = t201;
    *(uint8_t*)0x7fff001fef41 = t202;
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
    *(uint8_t*)0x7fff001fef67 = t203;
    *(uint8_t*)0x7fff001fef66 = t204;
    *(uint8_t*)0x7fff001fef65 = t205;
    *(uint8_t*)0x7fff001fef64 = t206;
    *(uint8_t*)0x7fff001fef63 = t207;
    *(uint8_t*)0x7fff001fef62 = t208;
    *(uint8_t*)0x7fff001fef61 = t209;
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
    *(uint8_t*)0x7fff001fef97 = t210;
    *(uint8_t*)0x7fff001fef96 = t211;
    *(uint8_t*)0x7fff001fef95 = t212;
    *(uint8_t*)0x7fff001fef94 = t213;
    *(uint8_t*)0x7fff001fef93 = t214;
    *(uint8_t*)0x7fff001fef92 = t215;
    *(uint8_t*)0x7fff001fef91 = t216;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t217;
    *(uint8_t*)0x7fff001fef9e = t218;
    *(uint8_t*)0x7fff001fef9d = t219;
    *(uint8_t*)0x7fff001fef9c = t220;
    *(uint8_t*)0x7fff001fef9b = t221;
    *(uint8_t*)0x7fff001fef9a = t222;
    *(uint8_t*)0x7fff001fef99 = t223;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t224;
    *(uint8_t*)0x7fff001fefb6 = t225;
    *(uint8_t*)0x7fff001fefb5 = t226;
    *(uint8_t*)0x7fff001fefb4 = t227;
    *(uint8_t*)0x7fff001fefb3 = t228;
    *(uint8_t*)0x7fff001fefb2 = t229;
    *(uint8_t*)0x7fff001fefb1 = t230;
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

    // 0x1404101c3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14217728c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14217729d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e48547: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e48556: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x21;
    *(uint8_t*)0x7fff001fed8e = 0x59;
    *(uint8_t*)0x7fff001fed8d = 0xb4;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x12;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0xc9;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x140e48562: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t231;
    *(uint8_t*)0x7fff001fed46 = t232;
    *(uint8_t*)0x7fff001fed45 = t233;
    *(uint8_t*)0x7fff001fed44 = t234;
    *(uint8_t*)0x7fff001fed43 = t235;
    *(uint8_t*)0x7fff001fed42 = t236;
    *(uint8_t*)0x7fff001fed41 = t237;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x140e4856e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t238;
    *(uint8_t*)0x7fff001fede6 = t239;
    *(uint8_t*)0x7fff001fede5 = t240;
    *(uint8_t*)0x7fff001fede4 = t241;
    *(uint8_t*)0x7fff001fede3 = t242;
    *(uint8_t*)0x7fff001fede2 = t243;
    *(uint8_t*)0x7fff001fede1 = t244;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x140e48577: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x140e48597: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x47f9013aae1bd7a4;

    // 0x140e485c7: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xb9;
    *(uint8_t*)0x7fff001fed26 = 0x1d;
    *(uint8_t*)0x7fff001fed25 = 0x5d;
    *(uint8_t*)0x7fff001fed24 = 0x92;
    *(uint8_t*)0x7fff001fed23 = 0x80;
    *(uint8_t*)0x7fff001fed22 = 0x5e;
    *(uint8_t*)0x7fff001fed21 = 0x1f;
    *(uint64_t*)0x7fff001fed20 = v2892;

    // 0x140e485ec: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t245;
    *(uint8_t*)0x7fff001fedee = t246;
    *(uint8_t*)0x7fff001feded = t247;
    *(uint8_t*)0x7fff001fedec = t248;
    *(uint8_t*)0x7fff001fedeb = t249;
    *(uint8_t*)0x7fff001fedea = t250;
    *(uint8_t*)0x7fff001fede9 = t251;
    *(uint64_t*)0x7fff001fede8 = v2936;

    // 0x140e485f8: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t252;
    *(uint8_t*)0x7fff001fed36 = t253;
    *(uint8_t*)0x7fff001fed35 = t254;
    *(uint8_t*)0x7fff001fed34 = t255;
    *(uint8_t*)0x7fff001fed33 = t256;
    *(uint8_t*)0x7fff001fed32 = t257;
    *(uint8_t*)0x7fff001fed31 = t258;
    *(uint64_t*)0x7fff001fed30 = v2949;

    // 0x140e48607: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2962;

    // 0x140e48616: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t259;
    *(uint8_t*)0x7fff001fed16 = t260;
    *(uint8_t*)0x7fff001fed15 = t261;
    *(uint8_t*)0x7fff001fed14 = t262;
    *(uint8_t*)0x7fff001fed13 = t263;
    *(uint8_t*)0x7fff001fed12 = t264;
    *(uint8_t*)0x7fff001fed11 = t265;
    *(uint64_t*)0x7fff001fed10 = v2975;

    // 0x140e4862d: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t266;
    *(uint8_t*)0x7fff001fed4e = t267;
    *(uint8_t*)0x7fff001fed4d = t268;
    *(uint8_t*)0x7fff001fed4c = t269;
    *(uint8_t*)0x7fff001fed4b = t270;
    *(uint8_t*)0x7fff001fed4a = t271;
    *(uint8_t*)0x7fff001fed49 = t272;
    *(uint64_t*)0x7fff001fed48 = v2990;

    // 0x140e4863c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t273;
    *(uint8_t*)0x7fff001fed3e = t274;
    *(uint8_t*)0x7fff001fed3d = t275;
    *(uint8_t*)0x7fff001fed3c = t276;
    *(uint8_t*)0x7fff001fed3b = t277;
    *(uint8_t*)0x7fff001fed3a = t278;
    *(uint8_t*)0x7fff001fed39 = t279;
    *(uint64_t*)0x7fff001fed38 = v3003;

    // 0x140e4864b: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t280;
    *(uint8_t*)0x7fff001fed1e = t281;
    *(uint8_t*)0x7fff001fed1d = t282;
    *(uint8_t*)0x7fff001fed1c = t283;
    *(uint8_t*)0x7fff001fed1b = t284;
    *(uint8_t*)0x7fff001fed1a = t285;
    *(uint8_t*)0x7fff001fed19 = t286;
    *(uint64_t*)0x7fff001fed18 = v3016;

    // 0x140e4865a: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3029;

    // 0x140e48669: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3042;

    // 0x140e48678: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t287;
    *(uint8_t*)0x7fff001fedae = t288;
    *(uint8_t*)0x7fff001fedad = t289;
    *(uint8_t*)0x7fff001fedac = t290;
    *(uint8_t*)0x7fff001fedab = t291;
    *(uint8_t*)0x7fff001fedaa = t292;
    *(uint8_t*)0x7fff001feda9 = t293;
    *(uint64_t*)0x7fff001feda8 = v3055;

    // 0x140e486bd: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0xca;
    *(uint8_t*)0x7fff001fed0e = 0x62;
    *(uint8_t*)0x7fff001fed0d = 0x5f;
    *(uint8_t*)0x7fff001fed0c = 0x6c;
    *(uint8_t*)0x7fff001fed0b = 0x80;
    *(uint8_t*)0x7fff001fed0a = 0x65;
    *(uint8_t*)0x7fff001fed09 = 0xe0;
    *(uint64_t*)0x7fff001fed08 = v3117;

    // 0x140e486cd: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v3138;

    // 0x140e48716: mov dword ptr [rsi + rcx], edx
    *(uint32_t*)0x7fff001fece0 = 0x7f5a2316;

    // 0x140e4873a: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint8_t*)0x7fff001fece8 = 0xff;
    *(uint128_t*)0x7fff001fece0 = 0xffffffffffffffffca625f6c8065e0e6;

    // 0x140e48758: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xffc25a416a52dd4c;

    // 0x140e487b1: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x46;
    *(uint8_t*)0x7fff001fee1e = 0xe;
    *(uint8_t*)0x7fff001fee1d = 0x5a;
    *(uint8_t*)0x7fff001fee1c = 0xde;
    *(uint8_t*)0x7fff001fee1b = 0xdc;
    *(uint8_t*)0x7fff001fee1a = 0x37;
    *(uint8_t*)0x7fff001fee19 = 0x8e;
    *(uint64_t*)0x7fff001fee18 = v3410;

    // 0x140e487d6: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3353;

    // 0x140e48807: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3526;

    // 0x140e4883a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xce445f9d0f9ce7b4;

    // 0x140e48844: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3599;

    // 0x140e48854: cmp r10, rax
    *(bytes<0>*)<sym> = 0xce445f9d0f9ce7b3;

    // 0x140e4885b: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3631;

    // 0x140e48868: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2917;

    // 0x140e48873: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2844;

    // 0x140e4887d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x26;
    *(uint8_t*)0x7fff001fee06 = 0x7;
    *(uint8_t*)0x7fff001fee05 = 0x62;
    *(uint8_t*)0x7fff001fee04 = 0x3f;
    *(uint8_t*)0x7fff001fee03 = 0x42;
    *(uint8_t*)0x7fff001fee02 = 0x57;
    *(uint8_t*)0x7fff001fee01 = 0x8c;
    *(uint64_t*)0x7fff001fee00 = v3687;

    // 0x140e4889b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xc5;
    *(uint8_t*)0x7fff001fee0e = 0x27;
    *(uint8_t*)0x7fff001fee0d = 0x85;
    *(uint8_t*)0x7fff001fee0c = 0x88;
    *(uint8_t*)0x7fff001fee0b = 0x2d;
    *(uint8_t*)0x7fff001fee0a = 0x1e;
    *(uint8_t*)0x7fff001fee09 = 0x94;
    *(uint64_t*)0x7fff001fee08 = v3717;

    // 0x140e488af: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140e4891b: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3874;

    // 0x140e489af: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e489f1: cmp r15, rdx
    *(bytes<0>*)<sym> = v3948;

    // 0x140e489f8: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3987;

    // 0x140e48a17: cmp r14, r10
    *(bytes<0>*)<sym> = v4030;

    // 0x140e48a2e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x13;
    *(uint8_t*)0x7fff001fed56 = 0xd7;
    *(uint8_t*)0x7fff001fed55 = 0x55;
    *(uint8_t*)0x7fff001fed54 = 0x1e;
    *(uint8_t*)0x7fff001fed53 = 0x38;
    *(uint8_t*)0x7fff001fed52 = 0xd2;
    *(uint8_t*)0x7fff001fed51 = 0x42;
    *(uint64_t*)0x7fff001fed50 = v4264;

    // 0x140e48a98: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v4379;

    // 0x140e48bc7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa242d7afdb9da1eb;

    // 0x140e48bd7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4743;

    // 0x140e48caa: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4977;

    // 0x140e48cf9: cmp r10, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x140e48d2d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5133;

    // 0x140e48d3b: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t295;
    *(uint8_t*)0x7fff001fed66 = t296;
    *(uint8_t*)0x7fff001fed65 = t297;
    *(uint8_t*)0x7fff001fed64 = t298;
    *(uint8_t*)0x7fff001fed63 = t299;
    *(uint8_t*)0x7fff001fed62 = t300;
    *(uint8_t*)0x7fff001fed61 = t301;
    *(uint64_t*)0x7fff001fed60 = v5162;

    // 0x140e48e06: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x39;
    *(uint8_t*)0x7fff001fedc6 = 0x94;
    *(uint8_t*)0x7fff001fedc5 = 0xdf;
    *(uint8_t*)0x7fff001fedc4 = 0xbc;
    *(uint8_t*)0x7fff001fedc3 = 0x63;
    *(uint8_t*)0x7fff001fedc2 = 0xd1;
    *(uint8_t*)0x7fff001fedc1 = 0x2b;
    *(uint64_t*)0x7fff001fedc0 = v4958;

    // 0x140e48e20: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5437;

    // 0x140e48e3e: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4110;

    // 0x140e48e76: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x910de10bef662455;

    // 0x140e48eae: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5604;

    // 0x140e48ebc: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x5c;
    *(uint8_t*)0x7fff001fed76 = 0x18;
    *(uint8_t*)0x7fff001fed75 = 0x9e;
    *(uint8_t*)0x7fff001fed74 = 0x12;
    *(uint8_t*)0x7fff001fed73 = 0x43;
    *(uint8_t*)0x7fff001fed72 = 0x16;
    *(uint8_t*)0x7fff001fed71 = 0x5f;
    *(uint64_t*)0x7fff001fed70 = v5635;

    // 0x140e48ec9: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5454;

    // 0x140e48f5d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5829;

    // 0x140e48f72: cmp rdi, rcx
    *(bytes<0>*)<sym> = t302;

    // 0x140e48f99: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5873;

    // 0x140e48fd8: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001fece7 = 0xc5;
    *(uint8_t*)0x7fff001fece6 = 0x27;
    *(uint8_t*)0x7fff001fece5 = 0x85;
    *(uint8_t*)0x7fff001fece4 = 0x88;
    *(uint8_t*)0x7fff001fece3 = 0x2d;
    *(uint8_t*)0x7fff001fece2 = 0x1e;
    *(uint8_t*)0x7fff001fece1 = 0x94;
    *(uint64_t*)0x7fff001fece0 = v5934;

    // 0x140e48ff0: cmp rbx, rax
    *(bytes<0>*)<sym> = t303;

    // 0x140e49034: cmp rbx, rax
    *(bytes<0>*)<sym> = t304;

    // 0x140e4903b: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t305;
    *(uint8_t*)0x7fff001fee2f = t305;

    // 0x140e49079: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6099;

    // 0x140e49087: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t306;
    *(uint8_t*)0x7fff001fedfe = t307;
    *(uint8_t*)0x7fff001fedfd = t308;
    *(uint8_t*)0x7fff001fedfc = t309;
    *(uint8_t*)0x7fff001fedfb = t310;
    *(uint8_t*)0x7fff001fedfa = t311;
    *(uint8_t*)0x7fff001fedf9 = t312;
    *(uint64_t*)0x7fff001fedf8 = v6123;

    // 0x140e490c6: movzx r13d, r12b
    *(bytes<0>*)<sym> = t313;
    *(bytes<0>*)<sym> = t314;

    // 0x140e490d8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xd;
    *(uint8_t*)0x7fff001fedee = 0xbe;
    *(uint8_t*)0x7fff001feded = 0x1e;
    *(uint8_t*)0x7fff001fedec = 0x84;
    *(uint8_t*)0x7fff001fedeb = 0x17;
    *(uint8_t*)0x7fff001fedea = 0x3d;
    *(uint8_t*)0x7fff001fede9 = 0xc6;
    *(uint64_t*)0x7fff001fede8 = v6238;

    // 0x140e49101: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6299;

    // 0x140e49187: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = 0xd;
    *(uint8_t*)0x7fff001fee46 = 0xbe;
    *(uint8_t*)0x7fff001fee45 = 0x1e;
    *(uint8_t*)0x7fff001fee44 = 0x84;
    *(uint8_t*)0x7fff001fee43 = 0x17;
    *(uint8_t*)0x7fff001fee42 = 0x3d;
    *(uint8_t*)0x7fff001fee41 = 0xc6;
    *(uint64_t*)0x7fff001fee40 = v6246;

    // 0x140e4918a: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6498;

    // 0x140e491ca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6616;

    // 0x140e491d8: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
    *(uint64_t*)0x7fff001fee70 = v6646;

    // 0x140e491fe: cmp r8, 0x48
    *(bytes<0>*)<sym> = t322;

    // 0x140e49202: adc esi, 0
    *(bytes<0>*)<sym> = t323;

    // 0x140e4924e: mov qword ptr [r14 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t324;
    *(uint8_t*)0x7fff001fee8e = t325;
    *(uint8_t*)0x7fff001fee8d = t326;
    *(uint8_t*)0x7fff001fee8c = t327;
    *(uint8_t*)0x7fff001fee8b = t328;
    *(uint8_t*)0x7fff001fee8a = t329;
    *(uint8_t*)0x7fff001fee89 = t330;
    *(uint64_t*)0x7fff001fee88 = v6818;

    // 0x140e49267: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t331;
    *(uint8_t*)0x7fff001feece = t332;
    *(uint8_t*)0x7fff001feecd = t333;
    *(uint8_t*)0x7fff001feecc = t334;
    *(uint8_t*)0x7fff001feecb = t335;
    *(uint8_t*)0x7fff001feeca = t336;
    *(uint8_t*)0x7fff001feec9 = t337;
    *(uint64_t*)0x7fff001feec8 = v6847;

    // 0x140e49283: mov qword ptr [r14 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6876;

    // 0x140e492be: or eax, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x140e492c0: cmp r10, r9
    *(bytes<0>*)<sym> = v6929;

    // 0x140e492c3: adc r14d, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x140e492c9: cmp r10, rdx
    *(bytes<0>*)<sym> = t340;

    // 0x140e492cc: sbb r14d, eax
    *(bytes<0>*)<sym> = t341;

    // 0x140e4932c: or r14d, edi
    *(bytes<0>*)<sym> = t342;

    // 0x140e4932f: cmp r8, rbx
    *(bytes<0>*)<sym> = v7102;

    // 0x140e49332: adc r15d, edi
    *(bytes<0>*)<sym> = t343;

    // 0x140e49338: cmp r8, rsi
    *(bytes<0>*)<sym> = t344;

    // 0x140e4933b: sbb r15d, r14d
    *(bytes<0>*)<sym> = t345;

    // 0x140e49381: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v7268;

    // 0x140e493eb: movzx eax, al
    *(bytes<0>*)<sym> = t353;
    *(bytes<0>*)<sym> = t354;

    // 0x140e493ee: or eax, r10d
    *(bytes<0>*)<sym> = t355;

    // 0x140e49402: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7343;

    // 0x140e49409: mov qword ptr [rbx + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v7426;

    // 0x140e49410: mov qword ptr [rbx + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7418;

    // 0x140e49458: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7563;

    // 0x140e494bc: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7673;

    // 0x140e494f6: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7728;

    // 0x140477a57: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x140477a5c;

    // 0x140477a64: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x7a;
    *(uint64_t*)0x7fff001feff8 = 0x140477a68;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t356;
    *(uint8_t*)0x7fff001feff6 = t357;
    *(uint8_t*)0x7fff001feff5 = t358;
    *(uint8_t*)0x7fff001feff4 = t359;
    *(uint8_t*)0x7fff001feff3 = t360;
    *(uint8_t*)0x7fff001feff2 = t361;
    *(uint8_t*)0x7fff001feff1 = t362;
    *(uint64_t*)0x7fff001feff0 = v7961;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t363;
    *(uint8_t*)0x7fff001fefee = t364;
    *(uint8_t*)0x7fff001fefed = t365;
    *(uint8_t*)0x7fff001fefec = t366;
    *(uint8_t*)0x7fff001fefeb = t367;
    *(uint8_t*)0x7fff001fefea = t368;
    *(uint8_t*)0x7fff001fefe9 = t369;
    *(uint64_t*)0x7fff001fefe8 = v7969;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t370;
    *(uint8_t*)0x7fff001fefe6 = t371;
    *(uint8_t*)0x7fff001fefe5 = t372;
    *(uint8_t*)0x7fff001fefe4 = t373;
    *(uint8_t*)0x7fff001fefe3 = t374;
    *(uint8_t*)0x7fff001fefe2 = t375;
    *(uint8_t*)0x7fff001fefe1 = t376;
    *(uint64_t*)0x7fff001fefe0 = v8001;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t377;
    *(uint8_t*)0x7fff001fefde = t378;
    *(uint8_t*)0x7fff001fefdd = t379;
    *(uint8_t*)0x7fff001fefdc = t380;
    *(uint8_t*)0x7fff001fefdb = t381;
    *(uint8_t*)0x7fff001fefda = t382;
    *(uint8_t*)0x7fff001fefd9 = t383;
    *(uint64_t*)0x7fff001fefd8 = v7999;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;
```
