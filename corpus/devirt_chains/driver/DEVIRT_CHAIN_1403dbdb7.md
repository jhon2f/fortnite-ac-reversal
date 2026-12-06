# Devirtualized pseudocode — chain driver_1403dbdb7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dbdb7` |
| seed | `0xa139cb0a172f2da8` |
| insns_emulated | `4000` |
| expected_insns | `1196` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x156c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1122 |
| raw mem_writes | 6741 |
| stmts after lifting | 7863 |
| constant-only writes before fold | 6893 |
| constant-only writes after fold  | 6893 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 6227 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff094
   rcx = 0x0
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x156e
```

## CSE common sub-expressions

```
    t1 = (v3666 - v3873)
    t2 = (v3883 + v3875)
    t3 = -(v4021)
    t4 = (v5617 ^ v5613)
    t5 = (v5619 * v5613)
    t6 = (v5630 >> 0x3c)
    t7 = (v5639 >> 0x20)
    t8 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
    t9 = (v5648 ^ v5626)
   t10 = (v5667 * v5613)
   t11 = (v5682 ^ v5680)
   t12 = (v5686 * v5680)
   t13 = (v5697 >> 0x3c)
   t14 = (v5706 >> 0x20)
   t15 = (v5708 >> (zext<64>(extract<7:0>(v5699)) & 0x3f))
   t16 = (v5724 ^ v5722)
   t17 = (v5726 * v5722)
   t18 = (v5737 >> 0x3c)
   t19 = (v5746 >> 0x20)
   t20 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
   t21 = (v5715 ^ v5693)
   t22 = (v5762 * v5680)
   t23 = (v5755 ^ v5733)
   t24 = (v5773 * v5722)
   t25 = (v5780 ^ v5769)
   t26 = (v5791 ^ v5784)
   t27 = (v5802 ^ v5800)
   t28 = (v5804 * v5800)
   t29 = (v5815 >> 0x3c)
   t30 = (v5824 >> 0x20)
   t31 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
   t32 = (v5833 ^ v5811)
   t33 = (v5840 * v5800)
   t34 = (v5847 ^ v5769)
   t35 = (v5858 ^ v5851)
   t36 = (v5678 ^ v5769)
   t37 = (v5909 + v5891)
   t38 = (v5860 | v5793)
   t39 = concat(0x0, ((v5931 == 1) ? 0x1 : 0x0))
   t40 = (v5937 ^ v5935)
   t41 = (v5939 * v5935)
   t42 = (v5950 >> 0x3c)
   t43 = (v5959 >> 0x20)
   t44 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
   t45 = (v5968 ^ v5946)
   t46 = (v5975 * v5935)
   t47 = (v5982 ^ v5769)
   t48 = concat(0x0, ((v6001 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v6007)
   t50 = (v5911 * v6015)
   t51 = (v6103 - v6099)
   t52 = (v6086 - v6117)
   t53 = (v6133 + v6125)
   t54 = (v6145 ^ v6143)
   t55 = (v6147 * v6143)
   t56 = (v6158 >> 0x3c)
   t57 = (v6167 >> 0x20)
   t58 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
   t59 = (v6176 ^ v6154)
   t60 = (v6195 * v6143)
   t61 = (v6208 ^ v6206)
   t62 = (v6212 * v6206)
   t63 = (v6223 >> 0x3c)
   t64 = (v6232 >> 0x20)
   t65 = (v6234 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
   t66 = (v6241 ^ v6219)
   t67 = (v6248 * v6206)
   t68 = (v6270 - v6187)
   t69 = (v6202 ^ v6255)
   t70 = (v6304 ^ v6297)
   t71 = (v6319 ^ v6317)
   t72 = (v6323 * v6317)
   t73 = (v6334 >> 0x3c)
   t74 = (v6343 >> 0x20)
   t75 = (v6345 >> (zext<64>(extract<7:0>(v6336)) & 0x3f))
   t76 = (v6352 ^ v6330)
   t77 = (v6359 * v6317)
   t78 = (v6366 ^ v6255)
   t79 = (v6377 ^ v6370)
   t80 = (v6379 | v6306)
   t81 = concat(extract<63:8>(v6306), ((v6395 == 1) ? 0x1 : 0x0))
   t82 = (v6401 ^ v6399)
   t83 = (v6405 * v6399)
   t84 = (v6416 >> 0x3c)
   t85 = (v6425 >> 0x20)
   t86 = (v6427 >> (zext<64>(extract<7:0>(v6418)) & 0x3f))
   t87 = concat(extract<63:8>(v6306), 0x0)
   t88 = (v6434 ^ v6412)
   t89 = (v6448 * v6399)
   t90 = (v6455 ^ v6255)
   t91 = concat(0x0, ((v6474 == 1) ? 0x1 : 0x0))
   t92 = (v6495 ^ v6493)
   t93 = (v6497 * v6493)
   t94 = (v6508 >> 0x3c)
   t95 = (v6517 >> 0x20)
   t96 = (v6519 >> (zext<64>(extract<7:0>(v6510)) & 0x3f))
   t97 = (v6526 ^ v6504)
   t98 = (v6533 * v6493)
   t99 = (v6540 ^ v6255)
  t100 = (v6562 - v6187)
  t101 = (v6580 + v6572)
  t102 = (v6594 ^ v6590)
  t103 = (v6596 * v6590)
  t104 = (v6607 >> 0x3c)
  t105 = (v6616 >> 0x20)
  t106 = (v6618 >> (zext<64>(extract<7:0>(v6609)) & 0x3f))
  t107 = (v6625 ^ v6603)
  t108 = (v6641 ^ v6639)
  t109 = (v6643 * v6639)
  t110 = (v6654 >> 0x3c)
  t111 = (v6663 >> 0x20)
  t112 = (v6665 >> (zext<64>(extract<7:0>(v6656)) & 0x3f))
  t113 = (v6632 * v6590)
  t114 = (v6672 ^ v6650)
  t115 = (v6683 * v6639)
  t116 = (v6679 ^ v6690)
  t117 = concat(0xb11dc4cee938ab, ((v6724 == 0) ? 0x1 : 0x0))
  t118 = (v6734 ^ v6732)
  t119 = (v6736 * v6732)
  t120 = (v6747 >> 0x3c)
  t121 = (v6756 >> 0x20)
  t122 = (v6758 >> (zext<64>(extract<7:0>(v6749)) & 0x3f))
  t123 = (v6765 ^ v6743)
  t124 = (v6785 * v6732)
  t125 = (v6792 ^ v6690)
  t126 = concat(0xe4d53767e85996, ((v6811 == 0) ? 0x1 : 0x0))
  t127 = (v6821 ^ v6819)
  t128 = (v6823 * v6819)
  t129 = (v6834 >> 0x3c)
  t130 = (v6843 >> 0x20)
  t131 = (v6845 >> (zext<64>(extract<7:0>(v6836)) & 0x3f))
  t132 = (v6852 ^ v6830)
  t133 = (v6859 * v6819)
  t134 = (v6866 ^ v6690)
  t135 = zext<?>(v6877)
  t136 = concat(extract<63:8>(v6878), (((v6811 == 0) ? 0x1 : 0x0) | ((v6724 == 0) ? 0x1 : 0x0)))
  t137 = concat(0x7646890d1bcd9a, ((v6895 == 0) ? 0x1 : 0x0))
  t138 = concat(extract<63:8>(v6878), ((((v6811 == 0) ? 0x1 : 0x0) | ((v6724 == 0) ? 0x1 : 0x0)) | ((v6895 == 0) ? 0x1 : 0x0)))
  t139 = zext<?>(v6911)
  t140 = (v6933 - v6925)
  t141 = (v6957 - v6949)
  t142 = (v6187 + v3330)
  t143 = (v6999 + v6991)
  t144 = (v3499 + v4077)
  t145 = (v7188 - v7179)
  t146 = (v7190 + v7198)
  t147 = concat(0xb05b5f7191d7f, ((v6384 == 0) ? 0x1 : 0x0))
  t148 = concat(0xb05b5f7191d7f, (((v6384 == 0) ? 0x1 : 0x0) | ((v6311 == 0) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((v6474 == 0) ? 0x1 : 0x0))
  t150 = concat(0x0, (((v6474 == 0) ? 0x1 : 0x0) | 0x1))
  t151 = concat(0xb05b5f7191d7f, ((((v6384 == 0) ? 0x1 : 0x0) | ((v6311 == 0) ? 0x1 : 0x0)) | (((v6474 == 0) ? 0x1 : 0x0) | 0x1)))
  t152 = zext<?>(v7368)
  t153 = concat(0xb05b5f7191d7f, (0xfb & ((((v6384 == 0) ? 0x1 : 0x0) | ((v6311 == 0) ? 0x1 : 0x0)) | (((v6474 == 0) ? 0x1 : 0x0) | 0x1))))
  t154 = zext<?>(v7408)
  t155 = (v7429 * v7422)
  t156 = (v7435 + v7431)
  t157 = (v7464 & 0xffffffffffffff00)
  t158 = (v7473 | v7466)
  t159 = (v7437 * v7482)
  t160 = (v7490 - v7475)
  t161 = (v7502 + v7494)
  t162 = (v7516 - v7475)
  t163 = (v7462 - v7546)
  t164 = -(v7635)
  t165 = -(v8022)
  t166 = (v8092 * v8086)
  t167 = concat(0x0, ((v6811 == 0) ? 0x1 : 0x0))
  t168 = concat(0x0, (((v6811 == 0) ? 0x1 : 0x0) | ((v6895 == 0) ? 0x1 : 0x0)))
  t169 = concat(0x0, ((((v6811 == 0) ? 0x1 : 0x0) | ((v6895 == 0) ? 0x1 : 0x0)) | ((v6724 == 0) ? 0x1 : 0x0)))
  t170 = concat(extract<63:8>(v8325), v7407)
  t171 = zext<?>(v8334)
  t172 = (v8337 * v8275)
  t173 = (v8348 + v4166)
  t174 = (v4185 + zext<?>(v8354))
  t175 = (v8401 - v8403)
  t176 = (v8500 - v8502)
  t177 = (v8524 - v8516)
  t178 = (v8534 + v8526)
  t179 = (v8556 - v8548)
  t180 = (v8572 - v8570)
  t181 = (v8582 + v8574)
  t182 = -(v8570)
  t183 = (v8612 + v8604)
  t184 = (v8548 + v3330)
  t185 = (v8646 + v8638)
  t186 = (v8681 * v8683)
  t187 = (v8689 * v8683)
  t188 = (v8695 + v8691)
  t189 = (v8717 + v8709)
  t190 = (v8739 + v8731)
  t191 = (v8761 + v8753)
  t192 = (v8685 + v3382)
  t193 = (v8815 + v8807)
  t194 = (v8817 + v7058)
  t195 = zext<?>(v8915)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v3343)
  t281 = extract<55:48>(v3343)
  t282 = extract<47:40>(v3343)
  t283 = extract<39:32>(v3343)
  t284 = extract<31:24>(v3343)
  t285 = extract<23:16>(v3343)
  t286 = extract<15:8>(v3343)
  t287 = extract<63:56>(v3369)
  t288 = extract<55:48>(v3369)
  t289 = extract<47:40>(v3369)
  t290 = extract<39:32>(v3369)
  t291 = extract<31:24>(v3369)
  t292 = extract<23:16>(v3369)
  t293 = extract<15:8>(v3369)
  t294 = extract<63:56>(v3421)
  t295 = extract<55:48>(v3421)
  t296 = extract<47:40>(v3421)
  t297 = extract<39:32>(v3421)
  t298 = extract<31:24>(v3421)
  t299 = extract<23:16>(v3421)
  t300 = extract<15:8>(v3421)
  t301 = extract<63:56>(v3434)
  t302 = extract<55:48>(v3434)
  t303 = extract<47:40>(v3434)
  t304 = extract<39:32>(v3434)
  t305 = extract<31:24>(v3434)
  t306 = extract<23:16>(v3434)
  t307 = extract<15:8>(v3434)
  t308 = extract<63:56>(v3447)
  t309 = extract<55:48>(v3447)
  t310 = extract<47:40>(v3447)
  t311 = extract<39:32>(v3447)
  t312 = extract<31:24>(v3447)
  t313 = extract<23:16>(v3447)
  t314 = extract<15:8>(v3447)
  t315 = extract<63:56>(v3486)
  t316 = extract<55:48>(v3486)
  t317 = extract<47:40>(v3486)
  t318 = extract<39:32>(v3486)
  t319 = extract<31:24>(v3486)
  t320 = extract<23:16>(v3486)
  t321 = extract<15:8>(v3486)
  t322 = extract<63:56>(v3499)
  t323 = extract<55:48>(v3499)
  t324 = extract<47:40>(v3499)
  t325 = extract<39:32>(v3499)
  t326 = extract<31:24>(v3499)
  t327 = extract<23:16>(v3499)
  t328 = extract<15:8>(v3499)
  t329 = extract<31:0>(v3369)
  t330 = extract<63:56>(v4023)
  t331 = extract<55:48>(v4023)
  t332 = extract<47:40>(v4023)
  t333 = extract<39:32>(v4023)
  t334 = extract<31:24>(v4023)
  t335 = extract<23:16>(v4023)
  t336 = extract<15:8>(v4023)
  t337 = extract<63:56>(v4077)
  t338 = extract<55:48>(v4077)
  t339 = extract<47:40>(v4077)
  t340 = extract<39:32>(v4077)
  t341 = extract<31:24>(v4077)
  t342 = extract<23:16>(v4077)
  t343 = extract<15:8>(v4077)
  t344 = extract<63:56>((v3499 + v4077))
  t345 = extract<55:48>((v3499 + v4077))
  t346 = extract<47:40>((v3499 + v4077))
  t347 = extract<39:32>((v3499 + v4077))
  t348 = extract<31:24>((v3499 + v4077))
  t349 = extract<23:16>((v3499 + v4077))
  t350 = extract<15:8>((v3499 + v4077))
  t351 = extract<31:24>(v4206)
  t352 = extract<23:16>(v4206)
  t353 = extract<15:8>(v4206)
  t354 = extract<31:0>(v4206)
  t355 = extract<63:56>(v5891)
  t356 = extract<55:48>(v5891)
  t357 = extract<47:40>(v5891)
  t358 = extract<39:32>(v5891)
  t359 = extract<31:24>(v5891)
  t360 = extract<23:16>(v5891)
  t361 = extract<15:8>(v5891)
  t362 = (v5986 - v5993)
  t363 = (extract<31:0>(v6005) & extract<31:0>(v5933))
  t364 = extract<63:56>(v6008)
  t365 = extract<55:48>(v6008)
  t366 = extract<47:40>(v6008)
  t367 = extract<39:32>(v6008)
  t368 = extract<31:24>(v6007)
  t369 = extract<23:16>(v6007)
  t370 = extract<15:8>(v6007)
  t371 = ((v6311 == 0) ? 0x1 : 0x0)
  t372 = ((v6384 == 0) ? 0x1 : 0x0)
  t373 = (v6459 - v6466)
  t374 = ((v6474 == 0) ? 0x1 : 0x0)
  t375 = extract<63:56>(v6544)
  t376 = extract<55:48>(v6544)
  t377 = extract<47:40>(v6544)
  t378 = extract<39:32>(v6544)
  t379 = extract<31:24>(v6544)
  t380 = extract<23:16>(v6544)
  t381 = extract<15:8>(v6544)
  t382 = (v6709 - v6716)
  t383 = ((v6724 == 0) ? 0x1 : 0x0)
  t384 = (v6796 - v6803)
  t385 = ((v6811 == 0) ? 0x1 : 0x0)
  t386 = extract<31:0>(v6813)
  t387 = (v6870 - v6887)
  t388 = ((v6895 == 0) ? 0x1 : 0x0)
  t389 = ((((v6811 == 0) ? 0x1 : 0x0) | ((v6724 == 0) ? 0x1 : 0x0)) | ((v6895 == 0) ? 0x1 : 0x0))
  t390 = zext<?>(v6910)
  t391 = extract<63:56>(v7058)
  t392 = extract<55:48>(v7058)
  t393 = extract<47:40>(v7058)
  t394 = extract<39:32>(v7058)
  t395 = extract<31:24>(v7058)
  t396 = extract<23:16>(v7058)
  t397 = extract<15:8>(v7058)
  t398 = extract<63:56>(v7158)
  t399 = extract<55:48>(v7158)
  t400 = extract<47:40>(v7158)
  t401 = extract<39:32>(v7158)
  t402 = extract<31:24>(v7158)
  t403 = extract<23:16>(v7158)
  t404 = extract<15:8>(v7158)
  t405 = extract<31:0>(v7361)
  t406 = (0xfb & ((((v6384 == 0) ? 0x1 : 0x0) | ((v6311 == 0) ? 0x1 : 0x0)) | (((v6474 == 0) ? 0x1 : 0x0) | 0x1)))
  t407 = zext<?>(v7407)
  t408 = extract<63:56>(v7409)
  t409 = extract<55:48>(v7409)
  t410 = extract<47:40>(v7409)
  t411 = extract<39:32>(v7409)
  t412 = extract<31:24>(v7408)
  t413 = extract<23:16>(v7408)
  t414 = extract<15:8>(v7408)
  t415 = extract<63:56>(v7768)
  t416 = extract<55:48>(v7768)
  t417 = extract<47:40>(v7768)
  t418 = extract<39:32>(v7768)
  t419 = extract<31:24>(v7768)
  t420 = extract<23:16>(v7768)
  t421 = extract<15:8>(v7768)
  t422 = extract<63:56>(v7781)
  t423 = extract<55:48>(v7781)
  t424 = extract<47:40>(v7781)
  t425 = extract<39:32>(v7781)
  t426 = extract<31:24>(v7781)
  t427 = extract<23:16>(v7781)
  t428 = extract<15:8>(v7781)
  t429 = extract<63:56>(v7484)
  t430 = extract<55:48>(v7484)
  t431 = extract<47:40>(v7484)
  t432 = extract<39:32>(v7484)
  t433 = extract<31:24>(v7484)
  t434 = extract<23:16>(v7484)
  t435 = extract<15:8>(v7484)
  t436 = extract<63:56>(v7898)
  t437 = extract<55:48>(v7898)
  t438 = extract<47:40>(v7898)
  t439 = extract<39:32>(v7898)
  t440 = extract<31:24>(v7898)
  t441 = extract<23:16>(v7898)
  t442 = extract<15:8>(v7898)
  t443 = extract<63:56>(v8210)
  t444 = extract<55:48>(v8210)
  t445 = extract<47:40>(v8210)
  t446 = extract<39:32>(v8210)
  t447 = extract<31:24>(v8210)
  t448 = extract<23:16>(v8210)
  t449 = extract<15:8>(v8210)
  t450 = extract<63:56>(v8243)
  t451 = extract<55:48>(v8243)
  t452 = extract<47:40>(v8243)
  t453 = extract<39:32>(v8243)
  t454 = extract<31:24>(v8243)
  t455 = extract<23:16>(v8243)
  t456 = extract<15:8>(v8243)
  t457 = extract<63:56>(v8360)
  t458 = extract<55:48>(v8360)
  t459 = extract<47:40>(v8360)
  t460 = extract<39:32>(v8360)
  t461 = extract<31:24>(v8360)
  t462 = extract<23:16>(v8360)
  t463 = extract<15:8>(v8360)
  t464 = extract<63:56>(v8352)
  t465 = extract<55:48>(v8352)
  t466 = extract<47:40>(v8352)
  t467 = extract<39:32>(v8352)
  t468 = extract<31:24>(v8352)
  t469 = extract<23:16>(v8352)
  t470 = extract<15:8>(v8352)
  t471 = extract<63:56>(v8662)
  t472 = extract<55:48>(v8662)
  t473 = extract<47:40>(v8662)
  t474 = extract<39:32>(v8662)
  t475 = extract<31:24>(v8662)
  t476 = extract<23:16>(v8662)
  t477 = extract<15:8>(v8662)
  t478 = concat(v8380, v8381, v8382, v8383, v8384, v8385, v8386, v8387, v8391, v8392, v8393, v8394, v8395, v8396, v8397, v8398)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140089c0d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14078ff65: mov rbp, rsp
    rbp = v2770;

    // 0x14078ff6f: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14078ff77: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14078ff7f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14078ffc0: mov r13, rax
    r13 = v2859;

    // 0x14079001d: imul r8, rax
    r8 = v2952;

    // 0x14079002b: mov rax, rsi
    rax = v2794;

    // 0x14079002e: mov r10, rsi
    r10 = v2794;

    // 0x140790031: xor r10, r9
    r10 = v2977;

    // 0x140790038: mov rcx, r10
    rcx = v2990;

    // 0x14079003f: mov rsi, r10
    rsi = v2990;

    // 0x140790056: mov r8, rax
    r8 = v2979;

    // 0x140790063: xor r8, r9
    r8 = v3048;

    // 0x14079006a: mov rcx, r8
    rcx = v3057;

    // 0x140790071: mov rdx, r8
    rdx = v3057;

    // 0x140790085: mov r10, rdx
    r10 = v3093;

    // 0x140790088: mov r8, rax
    r8 = v2979;

    // 0x14079008b: mov rdx, rax
    rdx = v2979;

    // 0x14079009f: xor r8, r9
    r8 = v3121;

    // 0x1407900a6: mov rcx, r8
    rcx = v3130;

    // 0x1407900ad: mov rbx, r8
    rbx = v3130;

    // 0x1407900ef: mov r15, r14
    r15 = v2796;

    // 0x140790100: mov r8, rdx
    r8 = v3108;

    // 0x14079010d: xor r8, rbx
    r8 = v3248;

    // 0x140790114: mov rcx, r8
    rcx = v3257;

    // 0x14079011b: mov r14, r8
    r14 = v3257;

    // 0x140790144: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14079014f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140790164: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140790170: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140790197: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1407901a6: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1407901b5: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1407901e2: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1407901f1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140790225: mov r8, rdi
    r8 = v3534;

    // 0x14079023f: mov rax, r13
    rax = v2861;

    // 0x14079024a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2923;

    // 0x14079024e: mov r8, rcx
    r8 = v3589;

    // 0x140790254: sub r8, r12
    r8 = v3593;

    // 0x140790267: add r14, r12
    r14 = v3619;

    // 0x14079026a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2892;

    // 0x140790272: add r14, r13
    r14 = v3627;

    // 0x140790285: mov r8, r9
    r8 = v3208;

    // 0x1407902b7: add r12, r9
    r12 = v3703;

    // 0x1407902d5: mov r13, rcx
    r13 = v3589;

    // 0x1407902d8: mov r14, rcx
    r14 = v3589;

    // 0x1407902eb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2960;

    // 0x1407902ef: imul r12, rcx
    r12 = v3766;

    // 0x140790329: mov r14, r9
    r14 = v3830;

    // 0x140790336: mov r10, rdx
    r10 = v3521;

    // 0x140790343: mov rax, qword ptr [rbp - 0x98]
    rax = v3434;

    // 0x14079034a: sub r8, rax
    r8 = t1;

    // 0x140790357: add r12, r8
    r12 = t2;

    // 0x140790367: mov r8, r13
    r8 = v3752;

    // 0x14079037a: imul r9, rcx
    r9 = v3914;

    // 0x14079037e: mov r13, r11
    r13 = v2792;

    // 0x140790387: mov r9, r14
    r9 = v3838;

    // 0x140790394: mov r14, qword ptr [rbp - 0x18]
    r14 = v2861;

    // 0x1407903a9: mov rdx, r13
    rdx = v3926;

    // 0x1407903b2: sub rbx, r9
    rbx = v3981;

    // 0x1407903c2: mov r11, rsi
    r11 = v3635;

    // 0x1407903c9: add r8, r9
    r8 = v3958;

    // 0x1407903cc: mov r9, rax
    r9 = v3873;

    // 0x1407903cf: neg r9
    r9 = t3;

    // 0x1407903d9: mov rax, r10
    rax = v3855;

    // 0x1407903dc: or rax, qword ptr [rbp - 0x48]
    rax = v3219;

    // 0x1407903ec: sub r9, r12
    r9 = v4023;

    // 0x1407903f7: lea r9, [r8 + rbp]
    r9 = v2782;

    // 0x140790405: mov r12, qword ptr [rbp - 0x40]
    r12 = v2829;

    // 0x14079044c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3369;

    // 0x140790453: mov rdi, r10
    rdi = v4166;

    // 0x140790456: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3408;

    // 0x14079045a: sub rdi, rsi
    rdi = v4215;

    // 0x14079045d: mov rbx, rax
    rbx = v4185;

    // 0x140790460: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3395;

    // 0x140790464: sbb rbx, rcx
    rbx = v4227;

    // 0x14079046f: add rdi, rsi
    rdi = v4217;

    // 0x1407904b7: mov r10, qword ptr [rbp - 0x10]
    r10 = v2923;

    // 0x1407904bb: mov rsi, r10
    rsi = v4328;

    // 0x1407904c1: sub rsi, rdi
    rsi = v4332;

    // 0x1407904db: add rcx, rdi
    rcx = v4369;

    // 0x1407904e2: add rcx, r8
    rcx = v4377;

    // 0x1407904ff: mov r11, qword ptr [rbp - 0x88]
    r11 = v3382;

    // 0x14079052a: add rdi, r8
    rdi = v4453;

    // 0x140790548: mov rsi, r10
    rsi = v4328;

    // 0x140790562: add rcx, rdi
    rcx = v4511;

    // 0x1407905ac: mov rdi, r10
    rdi = v4586;

    // 0x1407905b2: mov rcx, rdi
    rcx = v4590;

    // 0x1407905de: mov r12, rdx
    r12 = v4624;

    // 0x1407905e1: xor r12, r9
    r12 = v4626;

    // 0x1407905e8: mov rcx, r12
    rcx = v4637;

    // 0x1407905ef: mov r14, r12
    r14 = v4637;

    // 0x140790603: mov r8, rdx
    r8 = v4624;

    // 0x140790606: xor r8, r13
    r8 = v4666;

    // 0x14079060d: mov rcx, r8
    rcx = v4677;

    // 0x140790614: mov rax, r8
    rax = v4677;

    // 0x140790646: mov r14, rdx
    r14 = v4624;

    // 0x140790649: xor r14, r8
    r14 = v4744;

    // 0x140790650: mov rcx, r14
    rcx = v4755;

    // 0x140790657: mov r12, r14
    r12 = v4755;

    // 0x14079065e: shr r12, cl
    r12 = v4770;

    // 0x140790682: mov r12, rdx
    r12 = v4624;

    // 0x140790685: xor r12, r8
    r12 = v4811;

    // 0x14079068c: mov rcx, r12
    rcx = v4822;

    // 0x140790693: mov r13, r12
    r13 = v4822;

    // 0x1407906bd: mov r8, rdx
    r8 = v4624;

    // 0x1407906c4: mov rax, rdx
    rax = v4624;

    // 0x140790719: mov r13, r11
    r13 = v4415;

    // 0x14079074d: mov r9, rax
    r9 = v5109;

    // 0x140790750: add r8, rsi
    r8 = v5066;

    // 0x140790784: add rdx, rcx
    rdx = v5162;

    // 0x140790787: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2829;

    // 0x1407907b3: mov r14, qword ptr [rbp - 0x10]
    r14 = v2923;

    // 0x1407907b7: mov rax, r14
    rax = v5227;

    // 0x1407907d7: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3926;

    // 0x1407907e1: mov rsi, r10
    rsi = v5260;

    // 0x1407907f4: mov r11, qword ptr [rbp - 0x18]
    r11 = v2861;

    // 0x1407907ff: sub rax, rdx
    rax = v5294;

    // 0x140790817: add rsi, r8
    rsi = v5312;

    // 0x14079081d: add rcx, rdx
    rcx = v5343;

    // 0x140790820: mov r8, rbx
    r8 = v5182;

    // 0x140790827: add rcx, rsi
    rcx = v5351;

    // 0x140790866: add rbx, rax
    rbx = v5379;

    // 0x140790869: mov rax, r14
    rax = v5227;

    // 0x140790899: mov r14, qword ptr [rbp - 0x20]
    r14 = v2892;

    // 0x1407908a4: sub rax, rcx
    rax = v5478;

    // 0x1407908b8: add rsi, rdx
    rsi = v5496;

    // 0x1407908be: add rbx, rcx
    rbx = v5516;

    // 0x1407908c5: mov r9, r8
    r9 = v5359;

    // 0x1407908c8: add rbx, rsi
    rbx = v5524;

    // 0x1407908cb: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3830;

    // 0x1407908d2: sub rdx, r13
    rdx = v5546;

    // 0x1407908e6: mov r12, r15
    r12 = v3217;

    // 0x1407908f0: sub rax, r13
    rax = v5571;

    // 0x1407908f3: sub rax, rdx
    rax = v5579;

    // 0x140790903: add rdx, r13
    rdx = v5375;

    // 0x140790910: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3447;

    // 0x140790917: mov rsi, rdi
    rsi = v5615;

    // 0x14079091a: xor rsi, rax
    rsi = t4;

    // 0x14079091d: imul rsi, rax
    rsi = t5;

    // 0x140790921: mov rcx, rsi
    rcx = v5626;

    // 0x140790924: shr rcx, 0x3c
    rcx = t6;

    // 0x140790928: mov r8, rsi
    r8 = v5626;

    // 0x14079092b: shr r8, 0x20
    r8 = t7;

    // 0x14079092f: shr r8, cl
    r8 = t8;

    // 0x140790936: add r15, rdx
    r15 = v5605;

    // 0x140790939: xor r8, rsi
    r8 = t9;

    // 0x14079093c: imul r8, rax
    r8 = t10;

    // 0x140790940: mov r10, r8
    r10 = v5674;

    // 0x14079094d: mov rsi, rdi
    rsi = v5615;

    // 0x140790950: mov r11, rdi
    r11 = v5615;

    // 0x140790953: xor rsi, rdx
    rsi = t11;

    // 0x140790956: imul rsi, rdx
    rsi = t12;

    // 0x14079095a: mov rcx, rsi
    rcx = v5693;

    // 0x14079095d: shr rcx, 0x3c
    rcx = t13;

    // 0x140790961: mov rax, rsi
    rax = v5693;

    // 0x140790964: shr rax, 0x20
    rax = t14;

    // 0x140790968: shr rax, cl
    rax = t15;

    // 0x140790975: mov r8, r11
    r8 = v5684;

    // 0x140790978: xor r8, rdi
    r8 = t16;

    // 0x14079097b: imul r8, rdi
    r8 = t17;

    // 0x14079097f: mov rcx, r8
    rcx = v5733;

    // 0x140790982: shr rcx, 0x3c
    rcx = t18;

    // 0x140790986: mov r9, r8
    r9 = v5733;

    // 0x140790989: shr r9, 0x20
    r9 = t19;

    // 0x14079098d: shr r9, cl
    r9 = t20;

    // 0x140790990: xor rax, rsi
    rax = t21;

    // 0x140790993: imul rax, rdx
    rax = t22;

    // 0x140790997: xor r9, r8
    r9 = t23;

    // 0x14079099a: imul r9, rdi
    r9 = t24;

    // 0x14079099e: xor r9, rax
    r9 = t25;

    // 0x1407909ab: xor rsi, r9
    rsi = t26;

    // 0x1407909b8: mov rdi, r11
    rdi = v5684;

    // 0x1407909bb: xor rdi, rdx
    rdi = t27;

    // 0x1407909be: imul rdi, rdx
    rdi = t28;

    // 0x1407909c2: mov rcx, rdi
    rcx = v5811;

    // 0x1407909c5: shr rcx, 0x3c
    rcx = t29;

    // 0x1407909c9: mov r8, rdi
    r8 = v5811;

    // 0x1407909cc: shr r8, 0x20
    r8 = t30;

    // 0x1407909d0: shr r8, cl
    r8 = t31;

    // 0x1407909d3: xor r8, rdi
    r8 = t32;

    // 0x1407909d6: imul r8, rdx
    r8 = t33;

    // 0x1407909da: xor r8, rax
    r8 = t34;

    // 0x1407909e7: xor rcx, r8
    rcx = t35;

    // 0x1407909fa: xor r10, rax
    r10 = t36;

    // 0x140790a0e: add rdx, r10
    rdx = t37;

    // 0x140790a13: or rcx, rsi
    rcx = t38;

    // 0x140790a16: sete dil
    rdi = t39;

    // 0x140790a24: mov r8, r11
    r8 = v5684;

    // 0x140790a27: xor r8, rsi
    r8 = t40;

    // 0x140790a2a: imul r8, rsi
    r8 = t41;

    // 0x140790a2e: mov rcx, r8
    rcx = v5946;

    // 0x140790a31: shr rcx, 0x3c
    rcx = t42;

    // 0x140790a35: mov r9, r8
    r9 = v5946;

    // 0x140790a38: shr r9, 0x20
    r9 = t43;

    // 0x140790a3c: shr r9, cl
    r9 = t44;

    // 0x140790a3f: xor r9, r8
    r9 = t45;

    // 0x140790a42: imul r9, rsi
    r9 = t46;

    // 0x140790a46: xor r9, rax
    r9 = t47;

    // 0x140790a5b: sete al
    rax = t48;

    // 0x140790a5e: and eax, edi
    rax = t49;

    // 0x140790a60: mov rdi, rax
    rdi = v6008;

    // 0x140790a6a: mov rax, qword ptr [rbp - 0xc0]
    rax = v2979;

    // 0x140790a7b: xor rax, rsi
    rax = v6030;

    // 0x140790a82: mov rcx, rax
    rcx = v6039;

    // 0x140790a89: mov r8, rax
    r8 = v6039;

    // 0x140790a9e: mov rcx, r8
    rcx = v6079;

    // 0x140790aa5: imul rdx, rdi
    rdx = t50;

    // 0x140790ab3: sub rax, rdx
    rax = t51;

    // 0x140790abb: add rax, rdx
    rax = v6099;

    // 0x140790abe: sub rcx, rax
    rcx = t52;

    // 0x140790acb: add r10, rcx
    r10 = t53;

    // 0x140790ad8: mov rdi, r11
    rdi = v5684;

    // 0x140790adb: xor rdi, rsi
    rdi = t54;

    // 0x140790ade: imul rdi, rsi
    rdi = t55;

    // 0x140790ae2: mov rcx, rdi
    rcx = v6154;

    // 0x140790ae5: shr rcx, 0x3c
    rcx = t56;

    // 0x140790ae9: mov rdx, rdi
    rdx = v6154;

    // 0x140790aec: shr rdx, 0x20
    rdx = t57;

    // 0x140790af0: shr rdx, cl
    rdx = t58;

    // 0x140790afb: add r10, rax
    r10 = v6117;

    // 0x140790afe: xor rdx, rdi
    rdx = t59;

    // 0x140790b01: imul rdx, rsi
    rdx = t60;

    // 0x140790b0f: mov rsi, r11
    rsi = v5684;

    // 0x140790b12: mov r9, r11
    r9 = v5684;

    // 0x140790b15: xor rsi, rax
    rsi = t61;

    // 0x140790b18: imul rsi, rax
    rsi = t62;

    // 0x140790b1c: mov rcx, rsi
    rcx = v6219;

    // 0x140790b1f: shr rcx, 0x3c
    rcx = t63;

    // 0x140790b23: mov rdi, rsi
    rdi = v6219;

    // 0x140790b26: shr rdi, 0x20
    rdi = t64;

    // 0x140790b2a: shr rdi, cl
    rdi = t65;

    // 0x140790b2d: xor rdi, rsi
    rdi = t66;

    // 0x140790b30: imul rdi, rax
    rdi = t67;

    // 0x140790b37: mov r8, r14
    r8 = v5472;

    // 0x140790b47: sub r11, r10
    r11 = t68;

    // 0x140790b55: xor rdx, rdi
    rdx = t69;

    // 0x140790b62: xor rax, rdx
    rax = t70;

    // 0x140790b73: mov rsi, r9
    rsi = v6210;

    // 0x140790b76: mov r14, r9
    r14 = v6210;

    // 0x140790b79: xor rsi, rdx
    rsi = t71;

    // 0x140790b7c: imul rsi, rdx
    rsi = t72;

    // 0x140790b80: mov rcx, rsi
    rcx = v6330;

    // 0x140790b83: shr rcx, 0x3c
    rcx = t73;

    // 0x140790b87: mov r9, rsi
    r9 = v6330;

    // 0x140790b8a: shr r9, 0x20
    r9 = t74;

    // 0x140790b8e: shr r9, cl
    r9 = t75;

    // 0x140790b91: xor r9, rsi
    r9 = t76;

    // 0x140790b94: imul r9, rdx
    r9 = t77;

    // 0x140790b98: xor r9, rdi
    r9 = t78;

    // 0x140790ba5: xor rcx, r9
    rcx = t79;

    // 0x140790bac: or rcx, rax
    rcx = t80;

    // 0x140790baf: sete al
    rax = t81;

    // 0x140790bbc: mov rsi, r14
    rsi = v6321;

    // 0x140790bbf: mov r12, r14
    r12 = v6321;

    // 0x140790bc2: xor rsi, rdx
    rsi = t82;

    // 0x140790bc5: imul rsi, rdx
    rsi = t83;

    // 0x140790bc9: mov rcx, rsi
    rcx = v6412;

    // 0x140790bcc: shr rcx, 0x3c
    rcx = t84;

    // 0x140790bd0: mov r9, rsi
    r9 = v6412;

    // 0x140790bd3: shr r9, 0x20
    r9 = t85;

    // 0x140790bd7: shr r9, cl
    r9 = t86;

    // 0x140790bda: and al, r8b
    rax = t87;

    // 0x140790bdd: xor r9, rsi
    r9 = t88;

    // 0x140790be0: imul r9, rdx
    r9 = t89;

    // 0x140790be4: xor r9, rdi
    r9 = t90;

    // 0x140790bfa: sete r14b
    r14 = t91;

    // 0x140790c12: mov rdx, r12
    rdx = v6403;

    // 0x140790c15: xor rdx, rax
    rdx = t92;

    // 0x140790c18: imul rdx, rax
    rdx = t93;

    // 0x140790c1c: mov rcx, rdx
    rcx = v6504;

    // 0x140790c1f: shr rcx, 0x3c
    rcx = t94;

    // 0x140790c23: mov rsi, rdx
    rsi = v6504;

    // 0x140790c26: shr rsi, 0x20
    rsi = t95;

    // 0x140790c2a: shr rsi, cl
    rsi = t96;

    // 0x140790c2d: xor rsi, rdx
    rsi = t97;

    // 0x140790c30: imul rsi, rax
    rsi = t98;

    // 0x140790c34: xor rsi, rdi
    rsi = t99;

    // 0x140790c3e: mov rax, rsi
    rax = v6544;

    // 0x140790c41: sub rax, r10
    rax = t100;

    // 0x140790c44: sub rax, r11
    rax = v6564;

    // 0x140790c51: add r8, rax
    r8 = t101;

    // 0x140790c5e: mov r12, qword ptr [rbp - 0x28]
    r12 = v3369;

    // 0x140790c62: mov rsi, r12
    rsi = v6592;

    // 0x140790c65: xor rsi, r9
    rsi = t102;

    // 0x140790c68: imul rsi, r9
    rsi = t103;

    // 0x140790c6c: mov rcx, rsi
    rcx = v6603;

    // 0x140790c6f: shr rcx, 0x3c
    rcx = t104;

    // 0x140790c73: mov rdx, rsi
    rdx = v6603;

    // 0x140790c76: shr rdx, 0x20
    rdx = t105;

    // 0x140790c7a: shr rdx, cl
    rdx = t106;

    // 0x140790c7d: xor rdx, rsi
    rdx = t107;

    // 0x140790c8a: mov rsi, r12
    rsi = v6592;

    // 0x140790c8d: xor rsi, rdi
    rsi = t108;

    // 0x140790c90: imul rsi, rdi
    rsi = t109;

    // 0x140790c94: mov rcx, rsi
    rcx = v6650;

    // 0x140790c97: shr rcx, 0x3c
    rcx = t110;

    // 0x140790c9b: mov rax, rsi
    rax = v6650;

    // 0x140790c9e: shr rax, 0x20
    rax = t111;

    // 0x140790ca2: shr rax, cl
    rax = t112;

    // 0x140790ca5: imul rdx, r9
    rdx = t113;

    // 0x140790ca9: xor rax, rsi
    rax = t114;

    // 0x140790cac: imul rax, rdi
    rax = t115;

    // 0x140790cbb: xor rdx, rax
    rdx = t116;

    // 0x140790ccb: setne r9b
    r9 = t117;

    // 0x140790cdd: mov rsi, r12
    rsi = v6592;

    // 0x140790ce0: xor rsi, rdx
    rsi = t118;

    // 0x140790ce3: imul rsi, rdx
    rsi = t119;

    // 0x140790ce7: mov rcx, rsi
    rcx = v6743;

    // 0x140790cea: shr rcx, 0x3c
    rcx = t120;

    // 0x140790cee: mov rdi, rsi
    rdi = v6743;

    // 0x140790cf1: shr rdi, 0x20
    rdi = t121;

    // 0x140790cf5: shr rdi, cl
    rdi = t122;

    // 0x140790d06: xor rdi, rsi
    rdi = t123;

    // 0x140790d09: imul rdi, rdx
    rdi = t124;

    // 0x140790d0d: xor rdi, rax
    rdi = t125;

    // 0x140790d1d: setne bl
    rbx = t126;

    // 0x140790d2d: mov rdi, r12
    rdi = v6592;

    // 0x140790d30: xor rdi, rdx
    rdi = t127;

    // 0x140790d33: imul rdi, rdx
    rdi = t128;

    // 0x140790d37: mov rcx, rdi
    rcx = v6830;

    // 0x140790d3a: shr rcx, 0x3c
    rcx = t129;

    // 0x140790d3e: mov rsi, rdi
    rsi = v6830;

    // 0x140790d41: shr rsi, 0x20
    rsi = t130;

    // 0x140790d45: shr rsi, cl
    rsi = t131;

    // 0x140790d48: xor rsi, rdi
    rsi = t132;

    // 0x140790d4b: imul rsi, rdx
    rsi = t133;

    // 0x140790d4f: xor rsi, rax
    rsi = t134;

    // 0x140790d52: mov eax, ebx
    rax = t135;

    // 0x140790d54: or al, r9b
    rax = t136;

    // 0x140790d64: setne cl
    rcx = t137;

    // 0x140790d6a: or al, cl
    rax = t138;

    // 0x140790d6c: movzx edx, al
    rdx = t139;

    // 0x140790d6f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2829;

    // 0x140790d75: lea rax, [r10 + r11]
    rax = v6187;

    // 0x140790d79: add rax, r8
    rax = v6923;

    // 0x140790d86: sub rcx, rax
    rcx = t140;

    // 0x140790d8d: mov rdi, rdx
    rdi = v6916;

    // 0x140790d90: add rax, rcx
    rax = v6925;

    // 0x140790d9d: sub rdx, rax
    rdx = t141;

    // 0x140790da0: add r10, qword ptr [rbp - 0xc8]
    r10 = t142;

    // 0x140790da7: add r10, r11
    r10 = v6967;

    // 0x140790daa: add r10, r8
    r10 = v6975;

    // 0x140790dad: add r10, rcx
    r10 = v6983;

    // 0x140790dba: add rax, r10
    rax = t143;

    // 0x140790dbd: mov r9, rax
    r9 = v7001;

    // 0x140790dc0: mov rax, qword ptr [rbp - 0x30]
    rax = v5115;

    // 0x140790dce: mov r11, rax
    r11 = v7020;

    // 0x140790dd1: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5569;

    // 0x140790de1: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5188;

    // 0x140790de8: mov rax, r8
    rax = v7047;

    // 0x140790dee: add r9, rdx
    r9 = v7009;

    // 0x140790df5: add rax, qword ptr [rbp - 0x60]
    rax = v4077;

    // 0x140790df9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4062;

    // 0x140790dfd: add rsi, qword ptr [rbp - 0x98]
    rsi = v3434;

    // 0x140790e04: or r14, qword ptr [rbp - 0x10]
    r14 = v6280;

    // 0x140790e08: mov rcx, r14
    rcx = v7095;

    // 0x140790e0b: mov rdx, qword ptr [rbp - 0x50]
    rdx = t144;

    // 0x140790e13: add rsi, rcx
    rsi = v7087;

    // 0x140790e16: sub rax, rcx
    rax = v7077;

    // 0x140790e19: sub rdx, rcx
    rdx = v7104;

    // 0x140790e20: add rsi, rax
    rsi = v7110;

    // 0x140790e23: sub rdx, rax
    rdx = v7126;

    // 0x140790e2a: add rdx, rsi
    rdx = v7138;

    // 0x140790e3e: mov rbx, r15
    rbx = v7028;

    // 0x140790e41: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3343;

    // 0x140790e45: sub rsi, rax
    rsi = t145;

    // 0x140790e52: add rsi, rcx
    rsi = t146;

    // 0x140790e55: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4044;

    // 0x140790e59: or rdx, r14
    rdx = v7095;

    // 0x140790e5c: mov r15, r14
    r15 = v7095;

    // 0x140790e6b: add rax, rdx
    rax = v7179;

    // 0x140790e74: sub rsi, rdx
    rsi = v7200;

    // 0x140790e7f: sub rsi, r13
    rsi = v7269;

    // 0x140790e82: add r13, rax
    r13 = v7245;

    // 0x140790e9a: add r10, rsi
    r10 = v7310;

    // 0x140790e9d: mov cl, byte ptr [rbp - 2]
    rcx = t147;

    // 0x140790ea0: or cl, byte ptr [rbp - 3]
    rcx = t148;

    // 0x140790ea6: mov dl, byte ptr [rbp - 1]
    rdx = t149;

    // 0x140790ea9: or dl, al
    rdx = t150;

    // 0x140790eab: or cl, dl
    rcx = t151;

    // 0x140790ead: mov edx, ecx
    rdx = t152;

    // 0x140790eb4: and cl, dl
    rcx = t153;

    // 0x140790eb6: mov rax, r11
    rax = v7026;

    // 0x140790eb9: or rax, rdi
    rax = v6947;

    // 0x140790ec0: movzx ecx, cl
    rcx = t154;

    // 0x140790ec7: or rax, rcx
    rax = v7409;

    // 0x140790ed4: imul rcx, rax
    rcx = t155;

    // 0x140790ee2: add r13, rcx
    r13 = t156;

    // 0x140790eeb: mov r12, qword ptr [rbp - 0x118]
    r12 = v3421;

    // 0x140790ef2: mov rcx, r12
    rcx = v7462;

    // 0x140790ef5: and rcx, 0xffffffffffffff00
    rcx = t157;

    // 0x140790eff: or rax, rcx
    rax = t158;

    // 0x140790f02: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3926;

    // 0x140790f09: imul r13, rdx
    r13 = t159;

    // 0x140790f1b: sub rcx, rax
    rcx = t160;

    // 0x140790f28: add rdx, rcx
    rdx = t161;

    // 0x140790f30: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3830;

    // 0x140790f37: sub rdi, rax
    rdi = t162;

    // 0x140790f3a: add rax, rdx
    rax = v7475;

    // 0x140790f3d: sub rdi, rdx
    rdi = v7518;

    // 0x140790f48: add rdi, rax
    rdi = v7526;

    // 0x140790f4b: mov rax, r8
    rax = v7047;

    // 0x140790f4e: mov rdx, r8
    rdx = v7047;

    // 0x140790f72: or r14, rsi
    r14 = v7594;

    // 0x140790f7c: sub r12, rdi
    r12 = t163;

    // 0x140790f7f: mov r8, r12
    r8 = v7621;

    // 0x140790f86: add rdi, r8
    rdi = v7546;

    // 0x140790fc9: mov r9, qword ptr [rbp - 0x128]
    r9 = v2673;

    // 0x140790fd0: mov rax, qword ptr [rbp - 0x28]
    rax = v7058;

    // 0x140790fd7: mov rax, qword ptr [rbp - 0x50]
    rax = v7158;

    // 0x140791003: sub rax, rdi
    rax = t164;

    // 0x140791006: add rax, rcx
    rax = v7850;

    // 0x140791009: sub r12, r8
    r12 = v7621;

    // 0x140791011: add rdi, rax
    rdi = v7635;

    // 0x140791014: sub r12, rax
    r12 = v7866;

    // 0x14079101c: add r12, rdi
    r12 = v7878;

    // 0x140791041: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3658;

    // 0x14079104b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3219;

    // 0x140791056: sub rax, rcx
    rax = v7944;

    // 0x140791066: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2979;

    // 0x14079106d: mov rax, rdx
    rax = v7970;

    // 0x140791073: mov r10, qword ptr [rbp - 0x90]
    r10 = v3855;

    // 0x14079107e: sub rax, rcx
    rax = v7974;

    // 0x140791081: sub rax, r11
    rax = v7988;

    // 0x1407910a1: mov r12, qword ptr [rbp - 0x98]
    r12 = v3434;

    // 0x1407910a8: sub r13, r12
    r13 = t165;

    // 0x1407910af: mov r15, qword ptr [rbp - 0x120]
    r15 = v4023;

    // 0x1407910b6: sub r15, r13
    r15 = v8036;

    // 0x1407910b9: add rax, r15
    rax = v8038;

    // 0x1407910bc: add r15, qword ptr [rbp - 0x110]
    r15 = v8038;

    // 0x1407910c7: add r13, rax
    r13 = v8062;

    // 0x1407910ca: sub r15, rax
    r15 = v8054;

    // 0x1407910cd: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7095;

    // 0x1407910d1: mov rdx, rbx
    rdx = v8082;

    // 0x1407910d4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3447;

    // 0x1407910e9: imul rsi, r8
    rsi = t166;

    // 0x1407910fb: add rax, rsi
    rax = v8094;

    // 0x1407910fe: mov rsi, r12
    rsi = v8022;

    // 0x140791101: add rsi, r13
    rsi = v8112;

    // 0x14079110b: mov r12, rbx
    r12 = v8082;

    // 0x14079110e: sub r15, r13
    r15 = v8074;

    // 0x140791111: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7389;

    // 0x14079111d: or rbx, r12
    rbx = v8134;

    // 0x140791124: add rcx, qword ptr [rbp - 0x150]
    rcx = v3703;

    // 0x14079112b: add rcx, r11
    rcx = v8165;

    // 0x14079112e: add rcx, rbx
    rcx = v8173;

    // 0x140791138: mov rcx, rsi
    rcx = v8114;

    // 0x14079113b: add rcx, r13
    rcx = v8200;

    // 0x14079113e: add r15, rcx
    r15 = v8202;

    // 0x140791156: add rcx, r8
    rcx = v8086;

    // 0x140791159: add rax, rcx
    rax = v8235;

    // 0x14079115c: mov r8, qword ptr [rbp - 0x158]
    r8 = v3473;

    // 0x140791174: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3460;

    // 0x14079118e: mov bl, byte ptr [rbp - 5]
    rbx = t167;

    // 0x140791191: or bl, byte ptr [rbp - 4]
    rbx = t168;

    // 0x140791194: or bl, byte ptr [rbp - 6]
    rbx = t169;

    // 0x140791197: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2829;

    // 0x14079119d: mov r8, qword ptr [rbp - 0x30]
    r8 = v5115;

    // 0x1407911a4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7409;

    // 0x1407911a8: or cl, bl
    rcx = t170;

    // 0x1407911aa: movzx ecx, cl
    rcx = t171;

    // 0x1407911ad: or r8, rcx
    r8 = v8335;

    // 0x1407911b4: imul r8, rdx
    r8 = t172;

    // 0x1407911b8: add r8, qword ptr [rbp - 0x140]
    r8 = t173;

    // 0x1407911bf: adc rsi, qword ptr [rbp - 0x148]
    rsi = t174;

    // 0x1407911db: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3486;

    // 0x1407911e2: mov rax, qword ptr [rbp - 0x170]
    rax = v3356;

    // 0x1407911e9: sub rcx, rax
    rcx = t175;

    // 0x1407911ec: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7210;

    // 0x1407911f4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5205;

    // 0x1407911fb: add rax, rsi
    rax = v8403;

    // 0x1407911fe: sub rdx, rsi
    rdx = v8421;

    // 0x140791201: sub rcx, rsi
    rcx = v8405;

    // 0x140791204: mov r11, qword ptr [rbp - 0x18]
    r11 = v6947;

    // 0x14079120c: add rax, rdx
    rax = v8429;

    // 0x14079120f: sub rcx, rdx
    rcx = v8445;

    // 0x140791212: mov r8, qword ptr [rbp - 0x20]
    r8 = v7026;

    // 0x14079121a: add rcx, rax
    rcx = v8459;

    // 0x14079122e: mov rax, qword ptr [rbp - 0x108]
    rax = v5891;

    // 0x140791235: sub rcx, rax
    rcx = t176;

    // 0x14079123c: add rcx, rax
    rcx = v8502;

    // 0x14079123f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6079;

    // 0x140791243: sub rdx, rcx
    rdx = t177;

    // 0x140791250: add rax, rdx
    rax = t178;

    // 0x140791257: add rax, rcx
    rax = v8516;

    // 0x140791264: sub rcx, rax
    rcx = t179;

    // 0x14079126c: lea rdx, [rax + rcx]
    rdx = v8548;

    // 0x140791270: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6544;

    // 0x140791277: sub rdi, rdx
    rdi = t180;

    // 0x140791284: add rsi, rdi
    rsi = t181;

    // 0x14079128f: neg rdx
    rdx = t182;

    // 0x140791292: sub rdx, rsi
    rdx = v8596;

    // 0x14079129f: add rdi, rdx
    rdi = t183;

    // 0x1407912a2: add rax, qword ptr [rbp - 0xc8]
    rax = t184;

    // 0x1407912a9: add rax, rcx
    rax = v8622;

    // 0x1407912ac: add rax, rsi
    rax = v8630;

    // 0x1407912b9: add rcx, rax
    rcx = t185;

    // 0x1407912c0: mov r10, r8
    r10 = v8475;

    // 0x1407912c3: add rcx, rdi
    rcx = v8648;

    // 0x1407912d7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6008;

    // 0x1407912de: imul rax, rcx
    rax = t186;

    // 0x1407912ec: imul rdx, rcx
    rdx = t187;

    // 0x1407912fa: add rcx, rdx
    rcx = t188;

    // 0x140791302: sub rdx, rcx
    rdx = v8691;

    // 0x14079130f: add rsi, rdx
    rsi = t189;

    // 0x140791316: sub rdx, rsi
    rdx = v8709;

    // 0x140791323: add rdi, rdx
    rdi = t190;

    // 0x14079132a: sub rdx, rdi
    rdx = v8731;

    // 0x140791337: add r8, rdx
    r8 = t191;

    // 0x14079133e: add rax, qword ptr [rbp - 0x88]
    rax = t192;

    // 0x140791345: add rax, rcx
    rax = v8775;

    // 0x140791348: add rax, rsi
    rax = v8783;

    // 0x14079134b: add rax, rdi
    rax = v8791;

    // 0x14079134e: add rax, r8
    rax = v8799;

    // 0x14079135b: add rcx, rax
    rcx = t193;

    // 0x14079135e: add rcx, qword ptr [rbp - 0x28]
    rcx = t194;

    // 0x140791362: mov r12, r9
    r12 = v7766;

    // 0x14079136c: pop rbp
    rbp = v2057;

    // 0x1403fd247: mov rsp, r12
    rsp = v8833;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7781;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7333;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v7898;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8181;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8210;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8243;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t195;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8481;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fd257: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x1403dbdce: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140089c1e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140089c2f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14078ff64: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14078ff91: cmp r14, rax
    *(bytes<0>*)<sym> = 0x831eba4a33717139;

    // 0x14078ffa4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5eb99bdde1f19d2c;

    // 0x14078ffaa: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2829;

    // 0x14078ffba: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfa7c08c99ad2bde2;

    // 0x14078ffcd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfa7c08c99ad2bde1;

    // 0x14078ffdf: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x831eba4a3371713a;

    // 0x14078ffe5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2892;

    // 0x140790002: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2923;

    // 0x140790019: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2960;

    // 0x14079008e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2979;

    // 0x1407900ce: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3104;

    // 0x1407900f5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3219;

    // 0x140790141: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1ec53c8dea265500;

    // 0x140790148: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x45;
    *(uint8_t*)0x7fff001fed6e = 0x39;
    *(uint8_t*)0x7fff001fed6d = 0xb1;
    *(uint8_t*)0x7fff001fed6c = 0x6b;
    *(uint8_t*)0x7fff001fed6b = 0xee;
    *(uint8_t*)0x7fff001fed6a = 0x87;
    *(uint8_t*)0x7fff001fed69 = 0xa1;
    *(uint64_t*)0x7fff001fed68 = v3330;

    // 0x140790154: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t280;
    *(uint8_t*)0x7fff001fedbe = t281;
    *(uint8_t*)0x7fff001fedbd = t282;
    *(uint8_t*)0x7fff001fedbc = t283;
    *(uint8_t*)0x7fff001fedbb = t284;
    *(uint8_t*)0x7fff001fedba = t285;
    *(uint8_t*)0x7fff001fedb9 = t286;
    *(uint64_t*)0x7fff001fedb8 = v3343;

    // 0x14079015d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v3356;

    // 0x14079016c: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t287;
    *(uint8_t*)0x7fff001fee0e = t288;
    *(uint8_t*)0x7fff001fee0d = t289;
    *(uint8_t*)0x7fff001fee0c = t290;
    *(uint8_t*)0x7fff001fee0b = t291;
    *(uint8_t*)0x7fff001fee0a = t292;
    *(uint8_t*)0x7fff001fee09 = t293;
    *(uint64_t*)0x7fff001fee08 = v3369;

    // 0x140790178: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3382;

    // 0x140790187: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3395;

    // 0x140790193: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3408;

    // 0x14079019f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t294;
    *(uint8_t*)0x7fff001fed1e = t295;
    *(uint8_t*)0x7fff001fed1d = t296;
    *(uint8_t*)0x7fff001fed1c = t297;
    *(uint8_t*)0x7fff001fed1b = t298;
    *(uint8_t*)0x7fff001fed1a = t299;
    *(uint8_t*)0x7fff001fed19 = t300;
    *(uint64_t*)0x7fff001fed18 = v3421;

    // 0x1407901ae: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t301;
    *(uint8_t*)0x7fff001fed9e = t302;
    *(uint8_t*)0x7fff001fed9d = t303;
    *(uint8_t*)0x7fff001fed9c = t304;
    *(uint8_t*)0x7fff001fed9b = t305;
    *(uint8_t*)0x7fff001fed9a = t306;
    *(uint8_t*)0x7fff001fed99 = t307;
    *(uint64_t*)0x7fff001fed98 = v3434;

    // 0x1407901bd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t308;
    *(uint8_t*)0x7fff001fed86 = t309;
    *(uint8_t*)0x7fff001fed85 = t310;
    *(uint8_t*)0x7fff001fed84 = t311;
    *(uint8_t*)0x7fff001fed83 = t312;
    *(uint8_t*)0x7fff001fed82 = t313;
    *(uint8_t*)0x7fff001fed81 = t314;
    *(uint64_t*)0x7fff001fed80 = v3447;

    // 0x1407901cc: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3460;

    // 0x1407901db: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3473;

    // 0x1407901ea: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t315;
    *(uint8_t*)0x7fff001fecce = t316;
    *(uint8_t*)0x7fff001feccd = t317;
    *(uint8_t*)0x7fff001feccc = t318;
    *(uint8_t*)0x7fff001feccb = t319;
    *(uint8_t*)0x7fff001fecca = t320;
    *(uint8_t*)0x7fff001fecc9 = t321;
    *(uint64_t*)0x7fff001fecc8 = v3486;

    // 0x1407901f6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t322;
    *(uint8_t*)0x7fff001fede6 = t323;
    *(uint8_t*)0x7fff001fede5 = t324;
    *(uint8_t*)0x7fff001fede4 = t325;
    *(uint8_t*)0x7fff001fede3 = t326;
    *(uint8_t*)0x7fff001fede2 = t327;
    *(uint8_t*)0x7fff001fede1 = t328;
    *(uint64_t*)0x7fff001fede0 = v3499;

    // 0x140790204: mov dword ptr [r8 + rdi], r10d
    *(uint8_t*)0x7fff001fed53 = t291;
    *(uint8_t*)0x7fff001fed52 = t292;
    *(uint8_t*)0x7fff001fed51 = t293;
    *(uint32_t*)0x7fff001fed50 = t329;

    // 0x14079022b: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x140790242: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2861;

    // 0x14079028b: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0xbf;
    *(uint8_t*)0x7fff001fed06 = 0x38;
    *(uint8_t*)0x7fff001fed05 = 0x68;
    *(uint8_t*)0x7fff001fed04 = 0x9f;
    *(uint8_t*)0x7fff001fed03 = 0xda;
    *(uint8_t*)0x7fff001fed02 = 0x86;
    *(uint8_t*)0x7fff001fed01 = 0x40;
    *(uint64_t*)0x7fff001fed00 = v3658;

    // 0x1407902b0: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v3703;

    // 0x1407902c4: mov qword ptr [r9 + r14], r12
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v3722;

    // 0x140790314: mov word ptr [r12 + r9], r14w
    *(uint16_t*)0x7fff001fed50 = 0xb7a6;

    // 0x14079032c: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x84;
    *(uint8_t*)0x7fff001fed7e = 0x7e;
    *(uint8_t*)0x7fff001fed7d = 0xae;
    *(uint8_t*)0x7fff001fed7c = 0xe9;
    *(uint8_t*)0x7fff001fed7b = 0x23;
    *(uint8_t*)0x7fff001fed7a = 0xba;
    *(uint8_t*)0x7fff001fed79 = 0x18;
    *(uint64_t*)0x7fff001fed78 = v3830;

    // 0x14079033c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3855;

    // 0x1407903d2: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t330;
    *(uint8_t*)0x7fff001fed16 = t331;
    *(uint8_t*)0x7fff001fed15 = t332;
    *(uint8_t*)0x7fff001fed14 = t333;
    *(uint8_t*)0x7fff001fed13 = t334;
    *(uint8_t*)0x7fff001fed12 = t335;
    *(uint8_t*)0x7fff001fed11 = t336;
    *(uint64_t*)0x7fff001fed10 = v4023;

    // 0x1407903e0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4044;

    // 0x1407903e8: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v4062;

    // 0x1407903ef: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t337;
    *(uint8_t*)0x7fff001fedd6 = t338;
    *(uint8_t*)0x7fff001fedd5 = t339;
    *(uint8_t*)0x7fff001fedd4 = t340;
    *(uint8_t*)0x7fff001fedd3 = t341;
    *(uint8_t*)0x7fff001fedd2 = t342;
    *(uint8_t*)0x7fff001fedd1 = t343;
    *(uint64_t*)0x7fff001fedd0 = v4077;

    // 0x1407903f3: add qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t344;
    *(uint8_t*)0x7fff001fede6 = t345;
    *(uint8_t*)0x7fff001fede5 = t346;
    *(uint8_t*)0x7fff001fede4 = t347;
    *(uint8_t*)0x7fff001fede3 = t348;
    *(uint8_t*)0x7fff001fede2 = t349;
    *(uint8_t*)0x7fff001fede1 = t350;
    *(uint64_t*)0x7fff001fede0 = t144;

    // 0x14079041a: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x6a;
    *(uint8_t*)0x7fff001fecfe = 0xc;
    *(uint8_t*)0x7fff001fecfd = 0x7c;
    *(uint8_t*)0x7fff001fecfc = 0xd1;
    *(uint8_t*)0x7fff001fecfb = 0xaf;
    *(uint8_t*)0x7fff001fecfa = 0xe8;
    *(uint8_t*)0x7fff001fecf9 = 0x6f;
    *(uint64_t*)0x7fff001fecf8 = v4139;

    // 0x140790430: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x9a;
    *(uint8_t*)0x7fff001fecf6 = 0xe5;
    *(uint8_t*)0x7fff001fecf5 = 0xc4;
    *(uint8_t*)0x7fff001fecf4 = 0x89;
    *(uint8_t*)0x7fff001fecf3 = 0x6a;
    *(uint8_t*)0x7fff001fecf2 = 0x8b;
    *(uint8_t*)0x7fff001fecf1 = 0x5a;
    *(uint64_t*)0x7fff001fecf0 = v4166;

    // 0x14079043b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v4185;

    // 0x140790450: mov dword ptr [rbx + rdi], ecx
    *(uint8_t*)0x7fff001fed53 = t351;
    *(uint8_t*)0x7fff001fed52 = t352;
    *(uint8_t*)0x7fff001fed51 = t353;
    *(uint32_t*)0x7fff001fed50 = t354;

    // 0x140790483: movdqu xmmword ptr [r8 + r9], xmm1
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x1407904d1: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3926;

    // 0x140790537: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4457;

    // 0x140790578: mov byte ptr [rsi + rcx], bl
    *(uint8_t*)0x7fff001ff020 = 0x0;

    // 0x1407906e1: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4624;

    // 0x1407906eb: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x3;

    // 0x1407906f4: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140790793: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5188;

    // 0x1407907a2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5205;

    // 0x140790813: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5115;

    // 0x1407909ed: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xf;
    *(uint8_t*)0x7fff001fed96 = 0xc9;
    *(uint8_t*)0x7fff001fed95 = 0xdf;
    *(uint8_t*)0x7fff001fed94 = 0xe7;
    *(uint8_t*)0x7fff001fed93 = 0x53;
    *(uint8_t*)0x7fff001fed92 = 0x21;
    *(uint8_t*)0x7fff001fed91 = 0x6c;
    *(uint64_t*)0x7fff001fed90 = v5569;

    // 0x1407909f7: mov byte ptr [rbp - 7], dl
    *(uint8_t*)0x7fff001fee29 = 0xfa;

    // 0x1407909fd: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t355;
    *(uint8_t*)0x7fff001fed2e = t356;
    *(uint8_t*)0x7fff001fed2d = t357;
    *(uint8_t*)0x7fff001fed2c = t358;
    *(uint8_t*)0x7fff001fed2b = t359;
    *(uint8_t*)0x7fff001fed2a = t360;
    *(uint8_t*)0x7fff001fed29 = t361;
    *(uint64_t*)0x7fff001fed28 = v5891;

    // 0x140790a53: cmp r9, rax
    *(bytes<0>*)<sym> = t362;

    // 0x140790a5e: and eax, edi
    *(bytes<0>*)<sym> = t363;

    // 0x140790a63: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t364;
    *(uint8_t*)0x7fff001fed36 = t365;
    *(uint8_t*)0x7fff001fed35 = t366;
    *(uint8_t*)0x7fff001fed34 = t367;
    *(uint8_t*)0x7fff001fed33 = t368;
    *(uint8_t*)0x7fff001fed32 = t369;
    *(uint8_t*)0x7fff001fed31 = t370;
    *(uint64_t*)0x7fff001fed30 = v6008;

    // 0x140790aa1: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xc3;
    *(uint8_t*)0x7fff001fedde = 0x91;
    *(uint8_t*)0x7fff001feddd = 0x65;
    *(uint8_t*)0x7fff001feddc = 0x25;
    *(uint8_t*)0x7fff001feddb = 0x51;
    *(uint8_t*)0x7fff001fedda = 0xfb;
    *(uint8_t*)0x7fff001fedd9 = 0x5e;
    *(uint64_t*)0x7fff001fedd8 = v6079;

    // 0x140790b4d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6280;

    // 0x140790b65: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t371;
    *(uint8_t*)0x7fff001fee2d = t371;

    // 0x140790ba8: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t372;
    *(uint8_t*)0x7fff001fee2e = t372;

    // 0x140790bf1: cmp r9, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x140790bfe: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t374;
    *(uint8_t*)0x7fff001fee2f = t374;

    // 0x140790c37: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t375;
    *(uint8_t*)0x7fff001fed3e = t376;
    *(uint8_t*)0x7fff001fed3d = t377;
    *(uint8_t*)0x7fff001fed3c = t378;
    *(uint8_t*)0x7fff001fed3b = t379;
    *(uint8_t*)0x7fff001fed3a = t380;
    *(uint8_t*)0x7fff001fed39 = t381;
    *(uint64_t*)0x7fff001fed38 = v6544;

    // 0x140790cb0: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6486;

    // 0x140790cc8: cmp rdx, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x140790ccf: mov byte ptr [rbp - 6], r9b
    *(uint8_t*)0x7fff001fee2a = t383;
    *(uint8_t*)0x7fff001fee2a = t383;

    // 0x140790d02: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5659;

    // 0x140790d1a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x140790d20: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t385;
    *(uint8_t*)0x7fff001fee2b = t385;

    // 0x140790d52: mov eax, ebx
    *(bytes<0>*)<sym> = t386;

    // 0x140790d61: cmp rsi, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x140790d67: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = t388;
    *(uint8_t*)0x7fff001fee2c = t388;

    // 0x140790d6c: movzx edx, al
    *(bytes<0>*)<sym> = t389;
    *(bytes<0>*)<sym> = t390;

    // 0x140790df1: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t391;
    *(uint8_t*)0x7fff001fee0e = t392;
    *(uint8_t*)0x7fff001fee0d = t393;
    *(uint8_t*)0x7fff001fee0c = t394;
    *(uint8_t*)0x7fff001fee0b = t395;
    *(uint8_t*)0x7fff001fee0a = t396;
    *(uint8_t*)0x7fff001fee09 = t397;
    *(uint64_t*)0x7fff001fee08 = v7058;

    // 0x140790e2d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t398;
    *(uint8_t*)0x7fff001fede6 = t399;
    *(uint8_t*)0x7fff001fede5 = t400;
    *(uint8_t*)0x7fff001fede4 = t401;
    *(uint8_t*)0x7fff001fede3 = t402;
    *(uint8_t*)0x7fff001fede2 = t403;
    *(uint8_t*)0x7fff001fede1 = t404;
    *(uint64_t*)0x7fff001fede0 = v7158;

    // 0x140790e5f: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7095;

    // 0x140790e63: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7210;

    // 0x140790e77: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6947;

    // 0x140790e92: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7026;

    // 0x140790ead: mov edx, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x140790ebc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7389;

    // 0x140790ec0: movzx ecx, cl
    *(bytes<0>*)<sym> = t406;
    *(bytes<0>*)<sym> = t407;

    // 0x140790ec3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t408;
    *(uint8_t*)0x7fff001fedb6 = t409;
    *(uint8_t*)0x7fff001fedb5 = t410;
    *(uint8_t*)0x7fff001fedb4 = t411;
    *(uint8_t*)0x7fff001fedb3 = t412;
    *(uint8_t*)0x7fff001fedb2 = t413;
    *(uint8_t*)0x7fff001fedb1 = t414;
    *(uint64_t*)0x7fff001fedb0 = v7409;

    // 0x140790fa2: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x140790fb5: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x140790fc0: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x140790fc7: cmp edx, esi
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x140790fd4: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t415;
    *(uint8_t*)0x7fff001fee46 = t416;
    *(uint8_t*)0x7fff001fee45 = t417;
    *(uint8_t*)0x7fff001fee44 = t418;
    *(uint8_t*)0x7fff001fee43 = t419;
    *(uint8_t*)0x7fff001fee42 = t420;
    *(uint8_t*)0x7fff001fee41 = t421;
    *(uint64_t*)0x7fff001fee40 = v7768;

    // 0x140790fdb: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t422;
    *(uint8_t*)0x7fff001fee4e = t423;
    *(uint8_t*)0x7fff001fee4d = t424;
    *(uint8_t*)0x7fff001fee4c = t425;
    *(uint8_t*)0x7fff001fee4b = t426;
    *(uint8_t*)0x7fff001fee4a = t427;
    *(uint8_t*)0x7fff001fee49 = t428;
    *(uint64_t*)0x7fff001fee48 = v7781;

    // 0x140790fdf: mov qword ptr [r9 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v7333;

    // 0x140790fe3: mov qword ptr [r9 + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = t429;
    *(uint8_t*)0x7fff001feeee = t430;
    *(uint8_t*)0x7fff001feeed = t431;
    *(uint8_t*)0x7fff001feeec = t432;
    *(uint8_t*)0x7fff001feeeb = t433;
    *(uint8_t*)0x7fff001feeea = t434;
    *(uint8_t*)0x7fff001feee9 = t435;
    *(uint64_t*)0x7fff001feee8 = v7484;

    // 0x14079101f: mov qword ptr [r9 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t436;
    *(uint8_t*)0x7fff001fef2e = t437;
    *(uint8_t*)0x7fff001fef2d = t438;
    *(uint8_t*)0x7fff001fef2c = t439;
    *(uint8_t*)0x7fff001fef2b = t440;
    *(uint8_t*)0x7fff001fef2a = t441;
    *(uint8_t*)0x7fff001fef29 = t442;
    *(uint64_t*)0x7fff001fef28 = v7898;

    // 0x140791131: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v8181;

    // 0x140791141: mov qword ptr [r9 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t443;
    *(uint8_t*)0x7fff001fef96 = t444;
    *(uint8_t*)0x7fff001fef95 = t445;
    *(uint8_t*)0x7fff001fef94 = t446;
    *(uint8_t*)0x7fff001fef93 = t447;
    *(uint8_t*)0x7fff001fef92 = t448;
    *(uint8_t*)0x7fff001fef91 = t449;
    *(uint64_t*)0x7fff001fef90 = v8210;

    // 0x1407911aa: movzx ecx, cl
    *(bytes<0>*)<sym> = t407;

    // 0x1407911c6: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t450;
    *(uint8_t*)0x7fff001fef9e = t451;
    *(uint8_t*)0x7fff001fef9d = t452;
    *(uint8_t*)0x7fff001fef9c = t453;
    *(uint8_t*)0x7fff001fef9b = t454;
    *(uint8_t*)0x7fff001fef9a = t455;
    *(uint8_t*)0x7fff001fef99 = t456;
    *(uint64_t*)0x7fff001fef98 = v8243;

    // 0x1407911cd: mov qword ptr [r9 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = t457;
    *(uint8_t*)0x7fff001fefae = t458;
    *(uint8_t*)0x7fff001fefad = t459;
    *(uint8_t*)0x7fff001fefac = t460;
    *(uint8_t*)0x7fff001fefab = t461;
    *(uint8_t*)0x7fff001fefaa = t462;
    *(uint8_t*)0x7fff001fefa9 = t463;
    *(uint64_t*)0x7fff001fefa8 = v8360;

    // 0x1407911d4: mov qword ptr [r9 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = t464;
    *(uint8_t*)0x7fff001fefa6 = t465;
    *(uint8_t*)0x7fff001fefa5 = t466;
    *(uint8_t*)0x7fff001fefa4 = t467;
    *(uint8_t*)0x7fff001fefa3 = t468;
    *(uint8_t*)0x7fff001fefa2 = t469;
    *(uint8_t*)0x7fff001fefa1 = t470;
    *(uint64_t*)0x7fff001fefa0 = v8352;

    // 0x14079121d: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v8481;

    // 0x1407912c6: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t471;
    *(uint8_t*)0x7fff001fefde = t472;
    *(uint8_t*)0x7fff001fefdd = t473;
    *(uint8_t*)0x7fff001fefdc = t474;
    *(uint8_t*)0x7fff001fefdb = t475;
    *(uint8_t*)0x7fff001fefda = t476;
    *(uint8_t*)0x7fff001fefd9 = t477;
    *(uint64_t*)0x7fff001fefd8 = v8662;

    // 0x1403fd24a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x1403fd24f;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t478;

    // 0x1403fd257: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x1403fd25b;

    // 0x156c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff094 = 0xcc;
```
