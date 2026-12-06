# Devirtualized pseudocode — chain bdll_1803bff3a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bff3a` |
| seed | `0x757ebb1c951eb817` |
| insns_emulated | `944` |
| expected_insns | `5220` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803f79f1)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f79f1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 850 |
| raw mem_writes | 958 |
| stmts after lifting | 1808 |
| constant-only writes before fold | 1001 |
| constant-only writes after fold  | 1001 |
| byte-stores coalesced | 89 |
| stmts killed by DCE | 488 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xa056503a129c4b6d
   rcx = 0x1803f79e0
   rdx = 0xc8c58cc3ea6cb9d1
   r12 = 0x7fff001fee40
   r13 = 0x17fffb669
   rsp = 0x7fff001fee38
   rip = 0x1803f79f1
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2850)
    t2 = zext<?>(v2855)
    t3 = (v2863 >> 0x15)
    t4 = concat(0x0, ((v2881 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2889)
    t6 = (v2898 << 0x15)
    t7 = (v2856 | v2900)
    t8 = (v2914 >> 0x2a)
    t9 = concat(0x0, ((v2935 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2939)
   t11 = zext<?>(v2947)
   t12 = zext<?>(v2956)
   t13 = (v2948 << 0x2a)
   t14 = (v2907 & v2971)
   t15 = (v2973 | v2964)
   t16 = (v2846 >> 0x3f)
   t17 = concat(extract<63:8>(v2247), ((v3001 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((v2881 == 1) ? 0x1 : 0x0) & ((v3001 == 1) ? 0x1 : 0x0)))
   t19 = concat(0x0, ((((v2881 == 1) ? 0x1 : 0x0) & ((v3001 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v2989)))
   t20 = zext<?>(v3020)
   t21 = (v3021 << 0x3f)
   t22 = ((extract<0:0>((v2980 >> 0x3f)) == 0) ? v2980 : (v2980 & (v2980 - 0x8000000000000000)))
   t23 = (v3031 | v3023)
   t24 = (v3061 - v3033)
   t25 = (v4132 ^ v4128)
   t26 = (v4134 * v4128)
   t27 = (v4145 >> 0x3c)
   t28 = (v4154 >> 0x20)
   t29 = (v4156 >> (zext<64>(extract<7:0>(v4147)) & 0x3f))
   t30 = (v4172 ^ v4170)
   t31 = (v4174 * v4170)
   t32 = (v4185 >> 0x3c)
   t33 = (v4194 >> 0x20)
   t34 = (v4196 >> (zext<64>(extract<7:0>(v4187)) & 0x3f))
   t35 = (v4163 ^ v4141)
   t36 = (v4210 * v4128)
   t37 = (v4203 ^ v4181)
   t38 = (v4221 * v4170)
   t39 = (v4228 ^ v4217)
   t40 = (v4239 ^ v4232)
   t41 = (v4250 ^ v4248)
   t42 = (v4252 * v4248)
   t43 = (v4263 >> 0x3c)
   t44 = (v4272 >> 0x20)
   t45 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t46 = (v4281 ^ v4259)
   t47 = (v4288 * v4248)
   t48 = (v4295 ^ v4217)
   t49 = (v4306 ^ v4299)
   t50 = (v4308 | v4241)
   t51 = concat(0x0, ((v4331 == 1) ? 0x1 : 0x0))
   t52 = (v4337 ^ v4335)
   t53 = (v4339 * v4335)
   t54 = (v4350 >> 0x3c)
   t55 = (v4359 >> 0x20)
   t56 = (v4361 >> (zext<64>(extract<7:0>(v4352)) & 0x3f))
   t57 = (v4368 ^ v4346)
   t58 = (v4375 * v4335)
   t59 = (v4382 ^ v4217)
   t60 = concat(0x0, ((v4408 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4450)
   t62 = (v4499 * v4509)
   t63 = (v4527 + v4315)
   t64 = (v4748 - v4571)
   t65 = (v4959 - v4571)
   t66 = (v4961 - v4758)
   t67 = (v4981 ^ v4977)
   t68 = (v4983 * v4977)
   t69 = (v4994 >> 0x3c)
   t70 = (v5003 >> 0x20)
   t71 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
   t72 = (v5019 + v4969)
   t73 = (v5012 ^ v4990)
   t74 = (v5029 * v4977)
   t75 = (v5042 ^ v5040)
   t76 = (v5044 * v5040)
   t77 = (v5055 >> 0x3c)
   t78 = (v5064 >> 0x20)
   t79 = (v5066 >> (zext<64>(extract<7:0>(v5057)) & 0x3f))
   t80 = (v5073 ^ v5051)
   t81 = (v5080 * v5040)
   t82 = (v5036 ^ v5087)
   t83 = (v5100 ^ v5098)
   t84 = (v5102 * v5098)
   t85 = (v5113 >> 0x3c)
   t86 = (v5122 >> 0x20)
   t87 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
   t88 = (v5138 ^ v5091)
   t89 = (v5131 ^ v5109)
   t90 = (v5147 * v5098)
   t91 = (v5154 ^ v5087)
   t92 = (v5165 ^ v5158)
   t93 = (v4571 + v5178)
   t94 = (v5180 + v5182)
   t95 = (v5167 | v5140)
   t96 = concat(extract<63:8>(v4130), ((v5208 == 1) ? 0x1 : 0x0))
   t97 = (v5214 ^ v5212)
   t98 = (v5216 * v5212)
   t99 = (v5227 >> 0x3c)
  t100 = (v5236 >> 0x20)
  t101 = (v5238 >> (zext<64>(extract<7:0>(v5229)) & 0x3f))
  t102 = concat(extract<63:8>(v4130), (((v5208 == 1) ? 0x1 : 0x0) & 0x1))
  t103 = (v5245 ^ v5223)
  t104 = (v5259 * v5212)
  t105 = (v5266 ^ v5087)
  t106 = concat(0x0, ((v5292 == 1) ? 0x1 : 0x0))
  t107 = (v5300 ^ v5298)
  t108 = (v5302 * v5298)
  t109 = (v5313 >> 0x3c)
  t110 = (v5322 >> 0x20)
  t111 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
  t112 = zext<?>(v5339)
  t113 = zext<?>(v5342)
  t114 = (v5331 ^ v5309)
  t115 = (v5361 * v5298)
  t116 = (v5368 ^ v5087)
  t117 = (v5390 - v4571)
  t118 = (v5392 - v4758)
  t119 = (v5416 + v5408)
  t120 = (v5418 * v5343)
  t121 = (v5182 + v4571)
  t122 = (v5441 + v5437)
  t123 = (v5461 ^ v5457)
  t124 = (v5463 * v5457)
  t125 = (v5474 >> 0x3c)
  t126 = (v5483 >> 0x20)
  t127 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
  t128 = (v5499 - v5449)
  t129 = (v5492 ^ v5470)
  t130 = (v5509 * v5457)
  t131 = (v5522 ^ v5520)
  t132 = (v5524 * v5520)
  t133 = (v5535 >> 0x3c)
  t134 = (v5544 >> 0x20)
  t135 = (v5546 >> (zext<64>(extract<7:0>(v5537)) & 0x3f))
  t136 = (v5553 ^ v5531)
  t137 = (v5560 * v5520)
  t138 = (v5516 ^ v5567)
  t139 = (v5580 ^ v5578)
  t140 = (v5582 * v5578)
  t141 = (v5593 >> 0x3c)
  t142 = (v5602 >> 0x20)
  t143 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
  t144 = (v5618 ^ v5571)
  t145 = (v5611 ^ v5589)
  t146 = (v5627 * v5578)
  t147 = (v5634 ^ v5567)
  t148 = (v5645 ^ v5638)
  t149 = (v5647 | v5620)
  t150 = (v5663 ^ v5661)
  t151 = (v5665 * v5661)
  t152 = (v5676 >> 0x3c)
  t153 = (v5685 >> 0x20)
  t154 = (v5687 >> (zext<64>(extract<7:0>(v5678)) & 0x3f))
  t155 = (v5694 ^ v5672)
  t156 = (v5701 * v5661)
  t157 = (v5708 ^ v5567)
  t158 = (v5719 ^ v5712)
  t159 = (v5195 + v5437)
  t160 = (v5728 + v5738)
  t161 = (v5721 | v5654)
  t162 = concat(0x0, ((v5768 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v5774)
  t164 = (v5786 ^ v5784)
  t165 = (v5788 * v5784)
  t166 = (v5799 >> 0x3c)
  t167 = (v5808 >> 0x20)
  t168 = (v5810 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
  t169 = (v5817 ^ v5795)
  t170 = (v5824 * v5784)
  t171 = (v5831 ^ v5567)
  t172 = (v5835 - v4571)
  t173 = (v5842 - v4758)
  t174 = (v5858 - v5437)
  t175 = (v5866 - v5738)
  t176 = (v5882 + v5874)
  t177 = (v5884 * v5782)
  t178 = (v5892 + v5755)
  t179 = (v6046 - v6039)
  t180 = (v6056 + v6048)
  t181 = (v6077 | v5782)
  t182 = (v6084 | v5343)
  t183 = (v4451 | v6091)
  t184 = (v6058 * v6138)
  t185 = (v6128 + v6145)
  t186 = (v6172 * v6180)
  t187 = (v6210 * v6180)
  t188 = (v6216 + v6212)
  t189 = (v6218 * v3088)
  t190 = (v6230 * v6180)
  t191 = (v6236 + v6232)
  t192 = (v6238 * v3101)
  t193 = (v6762 * v6770)
  t194 = (v6772 + v6746)
  t195 = (v6784 - v6776)
  t196 = (v6794 + v6786)
  t197 = (v6810 - v6776)
  t198 = (v6812 - v6806)
  t199 = (v6830 + v6828)
  t200 = (v6846 - v6776)
  t201 = (v6848 - v6806)
  t202 = (v6874 + v6872)
  t203 = (v6720 - v6776)
  t204 = (v6892 - v6806)
  t205 = (v6776 + v6718)
  t206 = (v6908 + v6806)
  t207 = (v6876 * v6940)
  t208 = (v6924 - v6942)
  t209 = (v6932 + v6942)
  t210 = (v6962 + v6954)
  t211 = (v6964 + v6974)
  t212 = (v7121 * v6770)
  t213 = (v7115 - v7123)
  t214 = (v7135 + v7127)
  t215 = (v7127 - v7145)
  t216 = (v7119 + v7149)
  t217 = (v7177 + v7169)
  t218 = (v7179 * v6940)
  t219 = (v7169 - v7187)
  t220 = (v7199 + v7191)
  t221 = (v7191 - v7209)
  t222 = (v7221 + v7213)
  t223 = (v7223 * v5782)
  t224 = (v7003 + v7123)
  t225 = (v7235 + v7145)
  t226 = (v7251 + v7187)
  t227 = (v7259 + v7209)
  t228 = (v7267 + v7231)
  t229 = (v7275 + v7084)
  t230 = (v7283 + v5907)
  t231 = zext<?>(v7313)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2050)
  t240 = extract<55:48>(v2050)
  t241 = extract<47:40>(v2050)
  t242 = extract<39:32>(v2050)
  t243 = extract<31:24>(v2050)
  t244 = extract<23:16>(v2050)
  t245 = extract<15:8>(v2050)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2054)
  t275 = extract<55:48>(v2054)
  t276 = extract<47:40>(v2054)
  t277 = extract<39:32>(v2054)
  t278 = extract<31:24>(v2054)
  t279 = extract<23:16>(v2054)
  t280 = extract<15:8>(v2054)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2247)
  t289 = extract<55:48>(v2247)
  t290 = extract<47:40>(v2247)
  t291 = extract<39:32>(v2247)
  t292 = extract<31:24>(v2247)
  t293 = extract<23:16>(v2247)
  t294 = extract<15:8>(v2247)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2053)
  t303 = extract<55:48>(v2053)
  t304 = extract<47:40>(v2053)
  t305 = extract<39:32>(v2053)
  t306 = extract<31:24>(v2053)
  t307 = extract<23:16>(v2053)
  t308 = extract<15:8>(v2053)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v2805)
  t317 = extract<55:48>(v2805)
  t318 = extract<47:40>(v2805)
  t319 = extract<39:32>(v2805)
  t320 = extract<31:24>(v2805)
  t321 = extract<23:16>(v2805)
  t322 = extract<15:8>(v2805)
  t323 = extract<63:56>(v2820)
  t324 = extract<55:48>(v2820)
  t325 = extract<47:40>(v2820)
  t326 = extract<39:32>(v2820)
  t327 = extract<31:24>(v2820)
  t328 = extract<23:16>(v2820)
  t329 = extract<15:8>(v2820)
  t330 = extract<63:56>(v2833)
  t331 = extract<55:48>(v2833)
  t332 = extract<47:40>(v2833)
  t333 = extract<39:32>(v2833)
  t334 = extract<31:24>(v2833)
  t335 = extract<23:16>(v2833)
  t336 = extract<15:8>(v2833)
  t337 = extract<31:0>((0x10 + v2846))
  t338 = (v2850 & 0x1fffff)
  t339 = (v2855 - 0x10)
  t340 = (extract<31:0>(v2865) + extract<31:0>(v2887))
  t341 = (v2889 & 0x1fffff)
  t342 = (extract<31:0>(v2937) & extract<31:0>(v2887))
  t343 = (v2939 + extract<31:0>(v2916))
  t344 = (v2889 | v2947)
  t345 = (v2956 & 0x1fffff)
  t346 = ((((v2881 == 1) ? 0x1 : 0x0) & ((v3001 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v2989))
  t347 = zext<?>(v3019)
  t348 = extract<63:56>(v3088)
  t349 = extract<55:48>(v3088)
  t350 = extract<47:40>(v3088)
  t351 = extract<39:32>(v3088)
  t352 = extract<31:24>(v3088)
  t353 = extract<23:16>(v3088)
  t354 = extract<15:8>(v3088)
  t355 = extract<63:56>(v3101)
  t356 = extract<55:48>(v3101)
  t357 = extract<47:40>(v3101)
  t358 = extract<39:32>(v3101)
  t359 = extract<31:24>(v3101)
  t360 = extract<23:16>(v3101)
  t361 = extract<15:8>(v3101)
  t362 = (v4386 - v4393)
  t363 = (extract<31:0>(v4410) & extract<31:0>(v4333))
  t364 = extract<63:56>(v4509)
  t365 = extract<55:48>(v4509)
  t366 = extract<47:40>(v4509)
  t367 = extract<39:32>(v4509)
  t368 = extract<31:24>(v4450)
  t369 = extract<23:16>(v4450)
  t370 = extract<15:8>(v4450)
  t371 = extract<63:56>(v4758)
  t372 = extract<55:48>(v4758)
  t373 = extract<47:40>(v4758)
  t374 = extract<39:32>(v4758)
  t375 = extract<31:24>(v4758)
  t376 = extract<23:16>(v4758)
  t377 = extract<15:8>(v4758)
  t378 = (v5270 - v5277)
  t379 = (((v5208 == 1) ? 0x1 : 0x0) & 0x1)
  t380 = zext<?>(v5338)
  t381 = (extract<31:0>(v5296) & v5339)
  t382 = extract<63:56>(v5343)
  t383 = extract<55:48>(v5343)
  t384 = extract<47:40>(v5343)
  t385 = extract<39:32>(v5343)
  t386 = extract<31:24>(v5342)
  t387 = extract<23:16>(v5342)
  t388 = extract<15:8>(v5342)
  t389 = extract<63:56>(v5372)
  t390 = extract<55:48>(v5372)
  t391 = extract<47:40>(v5372)
  t392 = extract<39:32>(v5372)
  t393 = extract<31:24>(v5372)
  t394 = extract<23:16>(v5372)
  t395 = extract<15:8>(v5372)
  t396 = (extract<31:0>(v5772) & 0x1)
  t397 = extract<63:56>(v5782)
  t398 = extract<55:48>(v5782)
  t399 = extract<47:40>(v5782)
  t400 = extract<39:32>(v5782)
  t401 = extract<31:24>(v5774)
  t402 = extract<23:16>(v5774)
  t403 = extract<15:8>(v5774)
  t404 = extract<63:56>(v5907)
  t405 = extract<55:48>(v5907)
  t406 = extract<47:40>(v5907)
  t407 = extract<39:32>(v5907)
  t408 = extract<31:24>(v5907)
  t409 = extract<23:16>(v5907)
  t410 = extract<15:8>(v5907)
  t411 = extract<63:56>(v6149)
  t412 = extract<55:48>(v6149)
  t413 = extract<47:40>(v6149)
  t414 = extract<39:32>(v6149)
  t415 = extract<31:24>(v6149)
  t416 = extract<23:16>(v6149)
  t417 = extract<15:8>(v6149)
  t418 = extract<63:56>(v6191)
  t419 = extract<55:48>(v6191)
  t420 = extract<47:40>(v6191)
  t421 = extract<39:32>(v6191)
  t422 = extract<31:24>(v6191)
  t423 = extract<23:16>(v6191)
  t424 = extract<15:8>(v6191)
  t425 = extract<63:56>(v6584)
  t426 = extract<55:48>(v6584)
  t427 = extract<47:40>(v6584)
  t428 = extract<39:32>(v6584)
  t429 = extract<31:24>(v6584)
  t430 = extract<23:16>(v6584)
  t431 = extract<15:8>(v6584)
  t432 = extract<63:56>(v6597)
  t433 = extract<55:48>(v6597)
  t434 = extract<47:40>(v6597)
  t435 = extract<39:32>(v6597)
  t436 = extract<31:24>(v6597)
  t437 = extract<23:16>(v6597)
  t438 = extract<15:8>(v6597)
  t439 = extract<63:56>(v6610)
  t440 = extract<55:48>(v6610)
  t441 = extract<47:40>(v6610)
  t442 = extract<39:32>(v6610)
  t443 = extract<31:24>(v6610)
  t444 = extract<23:16>(v6610)
  t445 = extract<15:8>(v6610)
  t446 = extract<63:56>(v6226)
  t447 = extract<55:48>(v6226)
  t448 = extract<47:40>(v6226)
  t449 = extract<39:32>(v6226)
  t450 = extract<31:24>(v6226)
  t451 = extract<23:16>(v6226)
  t452 = extract<15:8>(v6226)
  t453 = extract<63:56>(v6246)
  t454 = extract<55:48>(v6246)
  t455 = extract<47:40>(v6246)
  t456 = extract<39:32>(v6246)
  t457 = extract<31:24>(v6246)
  t458 = extract<23:16>(v6246)
  t459 = extract<15:8>(v6246)
  t460 = extract<63:56>(v6978)
  t461 = extract<55:48>(v6978)
  t462 = extract<47:40>(v6978)
  t463 = extract<39:32>(v6978)
  t464 = extract<31:24>(v6978)
  t465 = extract<23:16>(v6978)
  t466 = extract<15:8>(v6978)
  t467 = concat(v7074, v7075, v7076, v7077, v7078, v7079, v7080, v7081, v6987, v6988, v6989, v6990, v6991, v6992, v6993, v6994)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f207f4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807b3159: mov rbp, rsp
    rbp = v2770;

    // 0x1807b3163: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807b316b: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1807b3177: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1807b317c: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1807b3188: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1807b3194: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1807b319c: mov r10, r12
    r10 = v2673;

    // 0x1807b319f: lea eax, [rcx + 0x10]
    rax = t1;

    // 0x1807b31a7: and eax, edx
    rax = t2;

    // 0x1807b31a9: mov rsi, rcx
    rsi = v2846;

    // 0x1807b31ac: shr rsi, 0x15
    rsi = t3;

    // 0x1807b31b5: setb dl
    rdx = t4;

    // 0x1807b31b8: add esi, edx
    rsi = t5;

    // 0x1807b31ba: mov rdi, rsi
    rdi = v2890;

    // 0x1807b31bd: shl rdi, 0x15
    rdi = t6;

    // 0x1807b31c1: or rax, rdi
    rax = t7;

    // 0x1807b31c4: mov rdi, rcx
    rdi = v2846;

    // 0x1807b31c7: shr rdi, 0x2a
    rdi = t8;

    // 0x1807b31d4: sete r8b
    r8 = t9;

    // 0x1807b31d8: and r8d, edx
    r8 = t10;

    // 0x1807b31db: add r8d, edi
    r8 = t11;

    // 0x1807b31de: or esi, r8d
    rsi = t12;

    // 0x1807b31e1: shl r8, 0x2a
    r8 = t13;

    // 0x1807b31ef: and rax, rdi
    rax = t14;

    // 0x1807b31f2: or rax, r8
    rax = t15;

    // 0x1807b31f5: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1807b31fd: shr rcx, 0x3f
    rcx = t16;

    // 0x1807b3207: sete bl
    rbx = t17;

    // 0x1807b320a: and dl, bl
    rdx = t18;

    // 0x1807b320c: xor dl, cl
    rdx = t19;

    // 0x1807b320e: movzx ecx, dl
    rcx = t20;

    // 0x1807b3211: shl rcx, 0x3f
    rcx = t21;

    // 0x1807b3215: btr rax, 0x3f
    rax = t22;

    // 0x1807b321a: or rax, rcx
    rax = t23;

    // 0x1807b3237: mov rcx, rdx
    rcx = v3059;

    // 0x1807b323a: sub rcx, rax
    rcx = t24;

    // 0x1807b323d: imul rcx, rsi
    rcx = v3063;

    // 0x1807b3241: mov r11, rsi
    r11 = v3057;

    // 0x1807b3248: mov rsi, qword ptr [r10 + 0xf0]
    rsi = v2247;

    // 0x1807b3256: mov rsi, qword ptr [r10 + 0x138]
    rsi = v2053;

    // 0x1807b3264: mov rsi, qword ptr [r10 + 0x170]
    rsi = v2411;

    // 0x1807b32af: mov rcx, r9
    rcx = v2818;

    // 0x1807b32b6: mov rdi, r9
    rdi = v2818;

    // 0x1807b32c9: mov rax, r11
    rax = v3075;

    // 0x1807b32cc: mov rbx, r11
    rbx = v3075;

    // 0x1807b32d3: imul rax, rdx
    rax = v3224;

    // 0x1807b32f5: mov r14, rsi
    r14 = v3269;

    // 0x1807b32f8: xor r14, r11
    r14 = v3271;

    // 0x1807b32ff: mov rcx, r14
    rcx = v3282;

    // 0x1807b3306: mov rax, r14
    rax = v3282;

    // 0x1807b3324: mov r14, rsi
    r14 = v3269;

    // 0x1807b3327: xor r14, r11
    r14 = v3330;

    // 0x1807b332e: mov rcx, r14
    rcx = v3341;

    // 0x1807b3335: mov rdi, r14
    rdi = v3341;

    // 0x1807b3360: mov r14, rsi
    r14 = v3269;

    // 0x1807b3363: xor r14, rax
    r14 = v3397;

    // 0x1807b336a: mov rcx, r14
    rcx = v3408;

    // 0x1807b3371: mov r15, r14
    r15 = v3408;

    // 0x1807b33a4: mov r14, rsi
    r14 = v3269;

    // 0x1807b33a7: xor r14, r11
    r14 = v3480;

    // 0x1807b33ae: mov rcx, r14
    rcx = v3491;

    // 0x1807b33b5: mov r15, r14
    r15 = v3491;

    // 0x1807b33bc: shr r15, cl
    r15 = v3506;

    // 0x1807b33fc: sub rax, r8
    rax = v3590;

    // 0x1807b340c: imul rcx, rbx
    rcx = v3612;

    // 0x1807b3428: sub rdx, r8
    rdx = v3224;

    // 0x1807b342b: add r8, r9
    r8 = v3261;

    // 0x1807b3434: imul rdx, r10
    rdx = v3670;

    // 0x1807b3446: mov rdx, rcx
    rdx = v3690;

    // 0x1807b3449: mov r12, rcx
    r12 = v3690;

    // 0x1807b344c: xor rdx, rax
    rdx = v3692;

    // 0x1807b3453: mov rcx, rdx
    rcx = v3705;

    // 0x1807b345a: mov r8, rdx
    r8 = v3705;

    // 0x1807b346b: mov rbx, r8
    rbx = v3741;

    // 0x1807b3478: mov r8, r12
    r8 = v3696;

    // 0x1807b347b: xor r8, rdx
    r8 = v3747;

    // 0x1807b3482: mov rcx, r8
    rcx = v3758;

    // 0x1807b3489: mov rax, r8
    rax = v3758;

    // 0x1807b349d: mov r10, r12
    r10 = v3696;

    // 0x1807b34a0: xor r10, r9
    r10 = v3787;

    // 0x1807b34a7: mov rcx, r10
    rcx = v3798;

    // 0x1807b34ae: mov r11, r10
    r11 = v3798;

    // 0x1807b3503: mov r10, r12
    r10 = v3696;

    // 0x1807b3506: xor r10, r8
    r10 = v3913;

    // 0x1807b350d: mov rcx, r10
    rcx = v3924;

    // 0x1807b3514: mov r11, r10
    r11 = v3924;

    // 0x1807b3546: or rcx, r9
    rcx = v3893;

    // 0x1807b3557: mov r10, r12
    r10 = v3696;

    // 0x1807b355a: xor r10, r9
    r10 = v4016;

    // 0x1807b3561: mov rcx, r10
    rcx = v4027;

    // 0x1807b3568: mov r11, r10
    r11 = v4027;

    // 0x1807b359d: mov r14, rax
    r14 = v4108;

    // 0x1807b35b1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2833;

    // 0x1807b35b5: mov r9, rbx
    r9 = v4130;

    // 0x1807b35b8: xor r9, r8
    r9 = t25;

    // 0x1807b35bb: imul r9, r8
    r9 = t26;

    // 0x1807b35bf: mov rcx, r9
    rcx = v4141;

    // 0x1807b35c2: shr rcx, 0x3c
    rcx = t27;

    // 0x1807b35c6: mov rax, r9
    rax = v4141;

    // 0x1807b35c9: shr rax, 0x20
    rax = t28;

    // 0x1807b35cd: shr rax, cl
    rax = t29;

    // 0x1807b35da: mov r11, rbx
    r11 = v4130;

    // 0x1807b35dd: xor r11, r10
    r11 = t30;

    // 0x1807b35e0: imul r11, r10
    r11 = t31;

    // 0x1807b35e4: mov rcx, r11
    rcx = v4181;

    // 0x1807b35e7: shr rcx, 0x3c
    rcx = t32;

    // 0x1807b35eb: mov r15, r11
    r15 = v4181;

    // 0x1807b35ee: shr r15, 0x20
    r15 = t33;

    // 0x1807b35f2: shr r15, cl
    r15 = t34;

    // 0x1807b35f5: xor rax, r9
    rax = t35;

    // 0x1807b35f8: imul rax, r8
    rax = t36;

    // 0x1807b35fc: xor r15, r11
    r15 = t37;

    // 0x1807b35ff: imul r15, r10
    r15 = t38;

    // 0x1807b3603: xor r15, rax
    r15 = t39;

    // 0x1807b3610: xor r9, r15
    r9 = t40;

    // 0x1807b361d: mov r10, rbx
    r10 = v4130;

    // 0x1807b3620: xor r10, r8
    r10 = t41;

    // 0x1807b3623: imul r10, r8
    r10 = t42;

    // 0x1807b3627: mov rcx, r10
    rcx = v4259;

    // 0x1807b362a: shr rcx, 0x3c
    rcx = t43;

    // 0x1807b362e: mov r11, r10
    r11 = v4259;

    // 0x1807b3631: shr r11, 0x20
    r11 = t44;

    // 0x1807b3635: shr r11, cl
    r11 = t45;

    // 0x1807b3638: xor r11, r10
    r11 = t46;

    // 0x1807b363b: imul r11, r8
    r11 = t47;

    // 0x1807b363f: xor r11, rax
    r11 = t48;

    // 0x1807b364c: xor rcx, r11
    rcx = t49;

    // 0x1807b364f: imul rdx, r14
    rdx = v3869;

    // 0x1807b3656: or rcx, r9
    rcx = t50;

    // 0x1807b3659: sete r8b
    r8 = t51;

    // 0x1807b3667: mov r10, rbx
    r10 = v4130;

    // 0x1807b366a: xor r10, r9
    r10 = t52;

    // 0x1807b366d: imul r10, r9
    r10 = t53;

    // 0x1807b3671: mov rcx, r10
    rcx = v4346;

    // 0x1807b3674: shr rcx, 0x3c
    rcx = t54;

    // 0x1807b3678: mov r11, r10
    r11 = v4346;

    // 0x1807b367b: shr r11, 0x20
    r11 = t55;

    // 0x1807b367f: shr r11, cl
    r11 = t56;

    // 0x1807b3682: xor r11, r10
    r11 = t57;

    // 0x1807b3685: imul r11, r9
    r11 = t58;

    // 0x1807b3689: xor r11, rax
    r11 = t59;

    // 0x1807b369c: sete r14b
    r14 = t60;

    // 0x1807b36aa: xor rsi, rax
    rsi = v4412;

    // 0x1807b36b1: mov rcx, rsi
    rcx = v4421;

    // 0x1807b36b8: mov r9, rsi
    r9 = v4421;

    // 0x1807b36c2: and r14d, r8d
    r14 = t61;

    // 0x1807b36d6: mov rax, r9
    rax = v4469;

    // 0x1807b36e9: mov rax, qword ptr [rbp - 0x28]
    rax = v3552;

    // 0x1807b36ed: or rax, r14
    rax = v4451;

    // 0x1807b36f7: imul r11, rax
    r11 = t62;

    // 0x1807b3705: mov rdi, r12
    rdi = v3696;

    // 0x1807b3708: xor rdi, rax
    rdi = v4531;

    // 0x1807b370f: mov rcx, rdi
    rcx = v4542;

    // 0x1807b3716: mov rsi, rdi
    rsi = v4542;

    // 0x1807b3720: add r11, rdx
    r11 = t63;

    // 0x1807b3734: mov rdx, r12
    rdx = v3696;

    // 0x1807b3737: xor rdx, rax
    rdx = v4590;

    // 0x1807b373e: mov rcx, rdx
    rcx = v4601;

    // 0x1807b3745: mov rdi, rdx
    rdi = v4601;

    // 0x1807b3770: mov rdi, r12
    rdi = v3696;

    // 0x1807b3773: mov r10, r12
    r10 = v3696;

    // 0x1807b3776: xor rdi, rdx
    rdi = v4657;

    // 0x1807b377d: mov rcx, rdi
    rcx = v4670;

    // 0x1807b3784: mov r8, rdi
    r8 = v4670;

    // 0x1807b37a5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2987;

    // 0x1807b37a9: mov r12, qword ptr [rbp - 0x20]
    r12 = v3075;

    // 0x1807b37be: sub r13, r11
    r13 = t64;

    // 0x1807b37c1: imul r13, rdx
    r13 = v4750;

    // 0x1807b37d5: mov rdi, r10
    rdi = v4661;

    // 0x1807b37d8: mov r15, r10
    r15 = v4661;

    // 0x1807b37df: xor rdi, rdx
    rdi = v4771;

    // 0x1807b37e6: mov rcx, rdi
    rcx = v4795;

    // 0x1807b37ed: mov r8, rdi
    r8 = v4795;

    // 0x1807b37f4: shr r8, cl
    r8 = v4810;

    // 0x1807b3816: mov r10, rdx
    r10 = v4866;

    // 0x1807b3823: mov rdi, r15
    rdi = v4775;

    // 0x1807b3826: xor rdi, rdx
    rdi = v4870;

    // 0x1807b382d: mov rcx, rdi
    rcx = v4881;

    // 0x1807b3834: mov r8, rdi
    r8 = v4881;

    // 0x1807b3856: mov rdx, r8
    rdx = v4941;

    // 0x1807b3859: sub rdx, r11
    rdx = t65;

    // 0x1807b385c: sub rdx, r13
    rdx = t66;

    // 0x1807b3869: mov r9, qword ptr [rbp - 0x10]
    r9 = v2833;

    // 0x1807b386d: mov rdi, r9
    rdi = v4979;

    // 0x1807b3870: xor rdi, rsi
    rdi = t67;

    // 0x1807b3873: imul rdi, rsi
    rdi = t68;

    // 0x1807b3877: mov rcx, rdi
    rcx = v4990;

    // 0x1807b387a: shr rcx, 0x3c
    rcx = t69;

    // 0x1807b387e: mov rax, rdi
    rax = v4990;

    // 0x1807b3881: shr rax, 0x20
    rax = t70;

    // 0x1807b3885: shr rax, cl
    rax = t71;

    // 0x1807b3892: add r15, rdx
    r15 = t72;

    // 0x1807b3895: xor rax, rdi
    rax = t73;

    // 0x1807b3898: imul rax, rsi
    rax = t74;

    // 0x1807b38a6: mov rdi, r9
    rdi = v4979;

    // 0x1807b38a9: xor rdi, rdx
    rdi = t75;

    // 0x1807b38ac: imul rdi, rdx
    rdi = t76;

    // 0x1807b38b0: mov rcx, rdi
    rcx = v5051;

    // 0x1807b38b3: shr rcx, 0x3c
    rcx = t77;

    // 0x1807b38b7: mov rsi, rdi
    rsi = v5051;

    // 0x1807b38ba: shr rsi, 0x20
    rsi = t78;

    // 0x1807b38be: shr rsi, cl
    rsi = t79;

    // 0x1807b38c1: xor rsi, rdi
    rsi = t80;

    // 0x1807b38c4: imul rsi, rdx
    rsi = t81;

    // 0x1807b38c8: xor rax, rsi
    rax = t82;

    // 0x1807b38d5: mov rdi, r9
    rdi = v4979;

    // 0x1807b38d8: xor rdi, rdx
    rdi = t83;

    // 0x1807b38db: imul rdi, rdx
    rdi = t84;

    // 0x1807b38df: mov rcx, rdi
    rcx = v5109;

    // 0x1807b38e2: shr rcx, 0x3c
    rcx = t85;

    // 0x1807b38e6: mov r8, rdi
    r8 = v5109;

    // 0x1807b38e9: shr r8, 0x20
    r8 = t86;

    // 0x1807b38ed: shr r8, cl
    r8 = t87;

    // 0x1807b38fa: xor rcx, rax
    rcx = t88;

    // 0x1807b38fd: xor r8, rdi
    r8 = t89;

    // 0x1807b3900: imul r8, rdx
    r8 = t90;

    // 0x1807b3904: xor r8, rsi
    r8 = t91;

    // 0x1807b3911: xor rax, r8
    rax = t92;

    // 0x1807b3918: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2792;

    // 0x1807b391c: lea r10, [r11 + rdx]
    r10 = t93;

    // 0x1807b3920: lea rdi, [r15 + r13]
    rdi = v4758;

    // 0x1807b3928: add r10, rdi
    r10 = t94;

    // 0x1807b392b: or rax, rcx
    rax = t95;

    // 0x1807b392e: sete bl
    rbx = t96;

    // 0x1807b393b: mov rdx, r9
    rdx = v4979;

    // 0x1807b393e: xor rdx, r8
    rdx = t97;

    // 0x1807b3941: imul rdx, r8
    rdx = t98;

    // 0x1807b3945: mov rcx, rdx
    rcx = v5223;

    // 0x1807b3948: shr rcx, 0x3c
    rcx = t99;

    // 0x1807b394c: mov rax, rdx
    rax = v5223;

    // 0x1807b394f: shr rax, 0x20
    rax = t100;

    // 0x1807b3953: shr rax, cl
    rax = t101;

    // 0x1807b3956: and bl, r12b
    rbx = t102;

    // 0x1807b3959: xor rax, rdx
    rax = t103;

    // 0x1807b395c: imul rax, r8
    rax = t104;

    // 0x1807b3960: xor rax, rsi
    rax = t105;

    // 0x1807b3972: sete dl
    rdx = t106;

    // 0x1807b3975: mov r8, rdx
    r8 = v5294;

    // 0x1807b3982: mov rdx, r9
    rdx = v4979;

    // 0x1807b3985: xor rdx, rax
    rdx = t107;

    // 0x1807b3988: imul rdx, rax
    rdx = t108;

    // 0x1807b398c: mov rcx, rdx
    rcx = v5309;

    // 0x1807b398f: shr rcx, 0x3c
    rcx = t109;

    // 0x1807b3993: mov r9, rdx
    r9 = v5309;

    // 0x1807b3996: shr r9, 0x20
    r9 = t110;

    // 0x1807b399a: shr r9, cl
    r9 = t111;

    // 0x1807b399d: movzx ecx, bl
    rcx = t112;

    // 0x1807b39a0: and r8d, ecx
    r8 = t113;

    // 0x1807b39a7: xor r9, rdx
    r9 = t114;

    // 0x1807b39aa: imul r9, rax
    r9 = t115;

    // 0x1807b39ae: xor r9, rsi
    r9 = t116;

    // 0x1807b39b5: mov rax, r9
    rax = v5372;

    // 0x1807b39b8: sub rax, r11
    rax = t117;

    // 0x1807b39bb: sub rax, r13
    rax = t118;

    // 0x1807b39be: sub rax, r15
    rax = v5400;

    // 0x1807b39cb: add r9, rax
    r9 = t119;

    // 0x1807b39ce: mov rax, qword ptr [rbp - 8]
    rax = v3641;

    // 0x1807b39d7: imul r9, r8
    r9 = t120;

    // 0x1807b39db: add rdi, r11
    rdi = t121;

    // 0x1807b39de: add rdi, r9
    rdi = t122;

    // 0x1807b39eb: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2805;

    // 0x1807b39f2: mov rax, r12
    rax = v5459;

    // 0x1807b39f5: xor rax, rsi
    rax = t123;

    // 0x1807b39f8: imul rax, rsi
    rax = t124;

    // 0x1807b39fc: mov rcx, rax
    rcx = v5470;

    // 0x1807b39ff: shr rcx, 0x3c
    rcx = t125;

    // 0x1807b3a03: mov rdx, rax
    rdx = v5470;

    // 0x1807b3a06: shr rdx, 0x20
    rdx = t126;

    // 0x1807b3a0a: shr rdx, cl
    rdx = t127;

    // 0x1807b3a17: sub r13, rdi
    r13 = t128;

    // 0x1807b3a1a: xor rdx, rax
    rdx = t129;

    // 0x1807b3a1d: imul rdx, rsi
    rdx = t130;

    // 0x1807b3a2b: mov rdi, r12
    rdi = v5459;

    // 0x1807b3a2e: xor rdi, rax
    rdi = t131;

    // 0x1807b3a31: imul rdi, rax
    rdi = t132;

    // 0x1807b3a35: mov rcx, rdi
    rcx = v5531;

    // 0x1807b3a38: shr rcx, 0x3c
    rcx = t133;

    // 0x1807b3a3c: mov rsi, rdi
    rsi = v5531;

    // 0x1807b3a3f: shr rsi, 0x20
    rsi = t134;

    // 0x1807b3a43: shr rsi, cl
    rsi = t135;

    // 0x1807b3a46: xor rsi, rdi
    rsi = t136;

    // 0x1807b3a49: imul rsi, rax
    rsi = t137;

    // 0x1807b3a4d: xor rdx, rsi
    rdx = t138;

    // 0x1807b3a5a: mov rax, r12
    rax = v5459;

    // 0x1807b3a5d: xor rax, r8
    rax = t139;

    // 0x1807b3a60: imul rax, r8
    rax = t140;

    // 0x1807b3a64: mov rcx, rax
    rcx = v5589;

    // 0x1807b3a67: shr rcx, 0x3c
    rcx = t141;

    // 0x1807b3a6b: mov rdi, rax
    rdi = v5589;

    // 0x1807b3a6e: shr rdi, 0x20
    rdi = t142;

    // 0x1807b3a72: shr rdi, cl
    rdi = t143;

    // 0x1807b3a7f: xor rcx, rdx
    rcx = t144;

    // 0x1807b3a82: xor rdi, rax
    rdi = t145;

    // 0x1807b3a85: imul rdi, r8
    rdi = t146;

    // 0x1807b3a89: xor rdi, rsi
    rdi = t147;

    // 0x1807b3a96: xor rax, rdi
    rax = t148;

    // 0x1807b3a99: or rax, rcx
    rax = t149;

    // 0x1807b3aa6: mov rdi, r12
    rdi = v5459;

    // 0x1807b3aa9: xor rdi, rdx
    rdi = t150;

    // 0x1807b3aac: imul rdi, rdx
    rdi = t151;

    // 0x1807b3ab0: mov rcx, rdi
    rcx = v5672;

    // 0x1807b3ab3: shr rcx, 0x3c
    rcx = t152;

    // 0x1807b3ab7: mov r8, rdi
    r8 = v5672;

    // 0x1807b3aba: shr r8, 0x20
    r8 = t153;

    // 0x1807b3abe: shr r8, cl
    r8 = t154;

    // 0x1807b3ac1: xor r8, rdi
    r8 = t155;

    // 0x1807b3ac4: imul r8, rdx
    r8 = t156;

    // 0x1807b3ac8: xor r8, rsi
    r8 = t157;

    // 0x1807b3ad5: xor rcx, r8
    rcx = t158;

    // 0x1807b3ad8: add r10, r9
    r10 = t159;

    // 0x1807b3ade: imul r13, rdx
    r13 = v5501;

    // 0x1807b3ae2: mov rbx, rdx
    rbx = v5736;

    // 0x1807b3ae9: add r10, r13
    r10 = t160;

    // 0x1807b3aec: or rcx, rax
    rcx = t161;

    // 0x1807b3af4: sete al
    rax = t162;

    // 0x1807b3af7: and eax, dword ptr [rbp - 8]
    rax = t163;

    // 0x1807b3afa: mov r8, rax
    r8 = v5775;

    // 0x1807b3b07: mov rdi, r12
    rdi = v5459;

    // 0x1807b3b0a: xor rdi, rax
    rdi = t164;

    // 0x1807b3b0d: imul rdi, rax
    rdi = t165;

    // 0x1807b3b11: mov rcx, rdi
    rcx = v5795;

    // 0x1807b3b14: shr rcx, 0x3c
    rcx = t166;

    // 0x1807b3b18: mov rdx, rdi
    rdx = v5795;

    // 0x1807b3b1b: shr rdx, 0x20
    rdx = t167;

    // 0x1807b3b1f: shr rdx, cl
    rdx = t168;

    // 0x1807b3b22: xor rdx, rdi
    rdx = t169;

    // 0x1807b3b25: imul rdx, rax
    rdx = t170;

    // 0x1807b3b29: xor rdx, rsi
    rdx = t171;

    // 0x1807b3b2c: sub rdx, r11
    rdx = t172;

    // 0x1807b3b2f: sub rdx, qword ptr [rbp - 0x50]
    rdx = t173;

    // 0x1807b3b33: sub rdx, r15
    rdx = v5850;

    // 0x1807b3b36: sub rdx, r9
    rdx = t174;

    // 0x1807b3b39: sub rdx, r13
    rdx = t175;

    // 0x1807b3b46: add rax, rdx
    rax = t176;

    // 0x1807b3b49: imul rax, r8
    rax = t177;

    // 0x1807b3b51: add rax, r10
    rax = t178;

    // 0x1807b3b62: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4661;

    // 0x1807b3b66: mov rdx, rdi
    rdx = v5928;

    // 0x1807b3b69: xor rdx, rax
    rdx = v5926;

    // 0x1807b3b70: mov rcx, rdx
    rcx = v5939;

    // 0x1807b3b77: mov rsi, rdx
    rsi = v5939;

    // 0x1807b3b92: mov rdx, rdi
    rdx = v5928;

    // 0x1807b3b95: xor rdx, rax
    rdx = v5979;

    // 0x1807b3b9c: mov rcx, rdx
    rcx = v5990;

    // 0x1807b3ba3: mov rdi, rdx
    rdi = v5990;

    // 0x1807b3bc4: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2820;

    // 0x1807b3bcb: sub rcx, rax
    rcx = t179;

    // 0x1807b3bd8: add rsi, rcx
    rsi = t180;

    // 0x1807b3bdb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4091;

    // 0x1807b3bdf: or rcx, qword ptr [rbp - 0x88]
    rcx = v3987;

    // 0x1807b3be6: mov rdx, rbx
    rdx = v5742;

    // 0x1807b3bed: or rdx, r8
    rdx = t181;

    // 0x1807b3bf0: or rdx, qword ptr [rbp - 0x20]
    rdx = t182;

    // 0x1807b3bf4: or r14, rdx
    r14 = t183;

    // 0x1807b3bf7: or r14, qword ptr [rbp - 0x90]
    r14 = v6098;

    // 0x1807b3bfe: or r14, rcx
    r14 = v6105;

    // 0x1807b3c01: or r14, qword ptr [rbp - 0x28]
    r14 = v6112;

    // 0x1807b3c12: mov r8, qword ptr [rbp - 0x30]
    r8 = v4912;

    // 0x1807b3c16: or r14, r8
    r14 = v6119;

    // 0x1807b3c19: imul rsi, r14
    rsi = t184;

    // 0x1807b3c1d: add rcx, rsi
    rcx = t185;

    // 0x1807b3c24: mov rax, qword ptr [rbp - 0x10]
    rax = v2833;

    // 0x1807b3c28: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3140;

    // 0x1807b3c2f: sub rax, rcx
    rax = v6168;

    // 0x1807b3c32: or rdx, r8
    rdx = v6091;

    // 0x1807b3c35: imul rax, rdx
    rax = t186;

    // 0x1807b3c39: add rax, rcx
    rax = v6187;

    // 0x1807b3c4a: imul rax, rdx
    rax = t187;

    // 0x1807b3c58: add r12, rax
    r12 = t188;

    // 0x1807b3c5b: imul r12, qword ptr [rbp - 0xc0]
    r12 = t189;

    // 0x1807b3c6d: imul rax, rdx
    rax = t190;

    // 0x1807b3c7b: add rbx, rax
    rbx = t191;

    // 0x1807b3c7e: imul rbx, qword ptr [rbp - 0xc8]
    rbx = t192;

    // 0x1807b3c93: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3114;

    // 0x1807b3cbb: add r9, rcx
    r9 = v6279;

    // 0x1807b3cd8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2818;

    // 0x1807b3cea: mov r8, rcx
    r8 = v6320;

    // 0x1807b3ced: mov r11, rcx
    r11 = v6320;

    // 0x1807b3cf9: mov r10, rdx
    r10 = v6312;

    // 0x1807b3d1c: mov rax, r11
    rax = v6344;

    // 0x1807b3d29: mov r11, rdx
    r11 = v6312;

    // 0x1807b3d68: or rdi, rax
    rdi = v6513;

    // 0x1807b3d6b: mov r13, qword ptr [rbp - 0x40]
    r13 = v2818;

    // 0x1807b3d6f: mov rax, r13
    rax = v6549;

    // 0x1807b3d7f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2848;

    // 0x1807b3d83: mov rsi, qword ptr [rbp - 8]
    rsi = v5907;

    // 0x1807b3d8a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6149;

    // 0x1807b3d92: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6191;

    // 0x1807b3db2: mov r12, rdx
    r12 = v6582;

    // 0x1807b3dd6: btr rdi, 0x3f
    rdi = v6542;

    // 0x1807b3de5: mov r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x1807b3def: add rdi, rax
    rdi = v6728;

    // 0x1807b3df2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4108;

    // 0x1807b3df9: imul rdi, r9
    rdi = v6736;

    // 0x1807b3dfd: mov rax, qword ptr [rbp - 0xa0]
    rax = v4469;

    // 0x1807b3e14: mov r10, qword ptr [rbp - 0x98]
    r10 = v4509;

    // 0x1807b3e1b: imul rdx, r10
    rdx = t193;

    // 0x1807b3e1f: add rdx, rdi
    rdx = t194;

    // 0x1807b3e22: mov rsi, r13
    rsi = v6549;

    // 0x1807b3e25: sub rsi, rdx
    rsi = t195;

    // 0x1807b3e32: add rax, rsi
    rax = t196;

    // 0x1807b3e35: mov r11, qword ptr [rbp - 0x38]
    r11 = v4730;

    // 0x1807b3e39: imul rax, r11
    rax = v6796;

    // 0x1807b3e3d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4941;

    // 0x1807b3e41: sub rsi, rdx
    rsi = t197;

    // 0x1807b3e44: sub rsi, rax
    rsi = t198;

    // 0x1807b3e47: mov rdi, rsi
    rdi = v6820;

    // 0x1807b3e54: add rsi, rdi
    rsi = t199;

    // 0x1807b3e57: mov r15, qword ptr [rbp - 0x30]
    r15 = v4912;

    // 0x1807b3e5f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5372;

    // 0x1807b3e63: sub rdi, rdx
    rdi = t200;

    // 0x1807b3e66: sub rdi, rax
    rdi = t201;

    // 0x1807b3e69: sub rdi, rsi
    rdi = v6856;

    // 0x1807b3e6c: mov rbx, rdi
    rbx = v6864;

    // 0x1807b3e79: add rdi, rbx
    rdi = t202;

    // 0x1807b3e7c: sub rcx, rdx
    rcx = t203;

    // 0x1807b3e7f: add rcx, qword ptr [rbp - 0xe8]
    rcx = v6884;

    // 0x1807b3e86: sub rcx, rax
    rcx = t204;

    // 0x1807b3e89: add rdx, r8
    rdx = t205;

    // 0x1807b3e8c: add rdx, rax
    rdx = t206;

    // 0x1807b3e8f: sub rcx, rsi
    rcx = v6900;

    // 0x1807b3e92: add rdx, rsi
    rdx = v6916;

    // 0x1807b3e95: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5343;

    // 0x1807b3e99: imul rdi, rbx
    rdi = t207;

    // 0x1807b3e9d: sub rcx, rdi
    rcx = t208;

    // 0x1807b3ea0: add rdx, rdi
    rdx = t209;

    // 0x1807b3ead: add rax, rdx
    rax = t210;

    // 0x1807b3eb0: mov r14, qword ptr [rbp - 0x58]
    r14 = v5736;

    // 0x1807b3eb4: imul rcx, r14
    rcx = v6946;

    // 0x1807b3eb8: add rax, rcx
    rax = t211;

    // 0x1807b3ecd: imul rcx, r9
    rcx = v6997;

    // 0x1807b3ed8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3197;

    // 0x1807b3ee2: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3849;

    // 0x1807b3f09: imul rax, r14
    rax = v7035;

    // 0x1807b3f18: movabs rax, 0xa056503a129c4b6d
    rax = 0xa056503a129c4b6d;

    // 0x1807b3f3e: imul rdx, r9
    rdx = v7113;

    // 0x1807b3f50: imul rdi, r10
    rdi = t212;

    // 0x1807b3f54: sub rdx, rdi
    rdx = t213;

    // 0x1807b3f61: add r8, rdx
    r8 = t214;

    // 0x1807b3f64: imul r8, r11
    r8 = v7137;

    // 0x1807b3f68: sub rdx, r8
    rdx = t215;

    // 0x1807b3f6b: add rsi, rdx
    rsi = t216;

    // 0x1807b3f6e: imul rsi, r15
    rsi = 0x0;

    // 0x1807b3f72: sub rdx, rsi
    rdx = v7149;

    // 0x1807b3f7f: add r9, rdx
    r9 = t217;

    // 0x1807b3f82: imul r9, rbx
    r9 = t218;

    // 0x1807b3f86: sub rdx, r9
    rdx = t219;

    // 0x1807b3f93: add r10, rdx
    r10 = t220;

    // 0x1807b3f96: imul r10, r14
    r10 = v7201;

    // 0x1807b3f9a: sub rdx, r10
    rdx = t221;

    // 0x1807b3fa7: add r11, rdx
    r11 = t222;

    // 0x1807b3faa: imul r11, qword ptr [rbp - 0x18]
    r11 = t223;

    // 0x1807b3faf: add rcx, rdi
    rcx = t224;

    // 0x1807b3fb2: add rcx, r8
    rcx = t225;

    // 0x1807b3fb5: add rcx, rsi
    rcx = v7243;

    // 0x1807b3fb8: add rcx, r9
    rcx = t226;

    // 0x1807b3fbb: add rcx, r10
    rcx = t227;

    // 0x1807b3fbe: add rcx, r11
    rcx = t228;

    // 0x1807b3fc1: add rcx, rax
    rcx = t229;

    // 0x1807b3fc4: add rcx, qword ptr [rbp - 8]
    rcx = t230;

    // 0x1807b3fcf: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803f79e0: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v7094;

    // 0x1803f79e8: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t231;

    // 0x1803bff42: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x1803bff47;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t232;
    *(uint8_t*)0x7fff001fee4e = t233;
    *(uint8_t*)0x7fff001fee4d = t234;
    *(uint8_t*)0x7fff001fee4c = t235;
    *(uint8_t*)0x7fff001fee4b = t236;
    *(uint8_t*)0x7fff001fee4a = t237;
    *(uint8_t*)0x7fff001fee49 = t238;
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
    *(uint8_t*)0x7fff001fee7f = t239;
    *(uint8_t*)0x7fff001fee7e = t240;
    *(uint8_t*)0x7fff001fee7d = t241;
    *(uint8_t*)0x7fff001fee7c = t242;
    *(uint8_t*)0x7fff001fee7b = t243;
    *(uint8_t*)0x7fff001fee7a = t244;
    *(uint8_t*)0x7fff001fee79 = t245;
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
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001feebf = t253;
    *(uint8_t*)0x7fff001feebe = t254;
    *(uint8_t*)0x7fff001feebd = t255;
    *(uint8_t*)0x7fff001feebc = t256;
    *(uint8_t*)0x7fff001feebb = t257;
    *(uint8_t*)0x7fff001feeba = t258;
    *(uint8_t*)0x7fff001feeb9 = t259;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t260;
    *(uint8_t*)0x7fff001feec6 = t261;
    *(uint8_t*)0x7fff001feec5 = t262;
    *(uint8_t*)0x7fff001feec4 = t263;
    *(uint8_t*)0x7fff001feec3 = t264;
    *(uint8_t*)0x7fff001feec2 = t265;
    *(uint8_t*)0x7fff001feec1 = t266;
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
    *(uint8_t*)0x7fff001feee7 = t267;
    *(uint8_t*)0x7fff001feee6 = t268;
    *(uint8_t*)0x7fff001feee5 = t269;
    *(uint8_t*)0x7fff001feee4 = t270;
    *(uint8_t*)0x7fff001feee3 = t271;
    *(uint8_t*)0x7fff001feee2 = t272;
    *(uint8_t*)0x7fff001feee1 = t273;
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
    *(uint8_t*)0x7fff001feeff = t274;
    *(uint8_t*)0x7fff001feefe = t275;
    *(uint8_t*)0x7fff001feefd = t276;
    *(uint8_t*)0x7fff001feefc = t277;
    *(uint8_t*)0x7fff001feefb = t278;
    *(uint8_t*)0x7fff001feefa = t279;
    *(uint8_t*)0x7fff001feef9 = t280;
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
    *(uint8_t*)0x7fff001fef0f = t281;
    *(uint8_t*)0x7fff001fef0e = t282;
    *(uint8_t*)0x7fff001fef0d = t283;
    *(uint8_t*)0x7fff001fef0c = t284;
    *(uint8_t*)0x7fff001fef0b = t285;
    *(uint8_t*)0x7fff001fef0a = t286;
    *(uint8_t*)0x7fff001fef09 = t287;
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
    *(uint8_t*)0x7fff001fef37 = t288;
    *(uint8_t*)0x7fff001fef36 = t289;
    *(uint8_t*)0x7fff001fef35 = t290;
    *(uint8_t*)0x7fff001fef34 = t291;
    *(uint8_t*)0x7fff001fef33 = t292;
    *(uint8_t*)0x7fff001fef32 = t293;
    *(uint8_t*)0x7fff001fef31 = t294;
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
    *(uint8_t*)0x7fff001fef67 = t295;
    *(uint8_t*)0x7fff001fef66 = t296;
    *(uint8_t*)0x7fff001fef65 = t297;
    *(uint8_t*)0x7fff001fef64 = t298;
    *(uint8_t*)0x7fff001fef63 = t299;
    *(uint8_t*)0x7fff001fef62 = t300;
    *(uint8_t*)0x7fff001fef61 = t301;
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
    *(uint8_t*)0x7fff001fef7f = t302;
    *(uint8_t*)0x7fff001fef7e = t303;
    *(uint8_t*)0x7fff001fef7d = t304;
    *(uint8_t*)0x7fff001fef7c = t305;
    *(uint8_t*)0x7fff001fef7b = t306;
    *(uint8_t*)0x7fff001fef7a = t307;
    *(uint8_t*)0x7fff001fef79 = t308;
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
    *(uint8_t*)0x7fff001fefbf = t309;
    *(uint8_t*)0x7fff001fefbe = t310;
    *(uint8_t*)0x7fff001fefbd = t311;
    *(uint8_t*)0x7fff001fefbc = t312;
    *(uint8_t*)0x7fff001fefbb = t313;
    *(uint8_t*)0x7fff001fefba = t314;
    *(uint8_t*)0x7fff001fefb9 = t315;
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

    // 0x1803bff51: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f20805: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f20816: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807b3158: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807b3167: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x5f;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0xaf;
    *(uint8_t*)0x7fff001fedec = 0xc5;
    *(uint8_t*)0x7fff001fedeb = 0xed;
    *(uint8_t*)0x7fff001fedea = 0x9e;
    *(uint8_t*)0x7fff001fede9 = 0x95;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1807b3170: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t316;
    *(uint8_t*)0x7fff001fed86 = t317;
    *(uint8_t*)0x7fff001fed85 = t318;
    *(uint8_t*)0x7fff001fed84 = t319;
    *(uint8_t*)0x7fff001fed83 = t320;
    *(uint8_t*)0x7fff001fed82 = t321;
    *(uint8_t*)0x7fff001fed81 = t322;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x1807b3181: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t323;
    *(uint8_t*)0x7fff001fed5e = t324;
    *(uint8_t*)0x7fff001fed5d = t325;
    *(uint8_t*)0x7fff001fed5c = t326;
    *(uint8_t*)0x7fff001fed5b = t327;
    *(uint8_t*)0x7fff001fed5a = t328;
    *(uint8_t*)0x7fff001fed59 = t329;
    *(uint64_t*)0x7fff001fed58 = v2820;

    // 0x1807b3190: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x1807b319f: lea eax, [rcx + 0x10]
    *(bytes<0>*)<sym> = t337;

    // 0x1807b31a7: and eax, edx
    *(bytes<0>*)<sym> = t338;

    // 0x1807b31b2: cmp eax, 0x10
    *(bytes<0>*)<sym> = t339;

    // 0x1807b31b8: add esi, edx
    *(bytes<0>*)<sym> = t340;

    // 0x1807b31ce: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t341;

    // 0x1807b31d8: and r8d, edx
    *(bytes<0>*)<sym> = t342;

    // 0x1807b31db: add r8d, edi
    *(bytes<0>*)<sym> = t343;

    // 0x1807b31de: or esi, r8d
    *(bytes<0>*)<sym> = t344;

    // 0x1807b3201: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t345;

    // 0x1807b320e: movzx ecx, dl
    *(bytes<0>*)<sym> = t346;
    *(bytes<0>*)<sym> = t347;

    // 0x1807b3229: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x61ec4403e7191c04;

    // 0x1807b3244: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2848;

    // 0x1807b324f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t348;
    *(uint8_t*)0x7fff001fed76 = t349;
    *(uint8_t*)0x7fff001fed75 = t350;
    *(uint8_t*)0x7fff001fed74 = t351;
    *(uint8_t*)0x7fff001fed73 = t352;
    *(uint8_t*)0x7fff001fed72 = t353;
    *(uint8_t*)0x7fff001fed71 = t354;
    *(uint64_t*)0x7fff001fed70 = v3088;

    // 0x1807b325d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t355;
    *(uint8_t*)0x7fff001fed6e = t356;
    *(uint8_t*)0x7fff001fed6d = t357;
    *(uint8_t*)0x7fff001fed6c = t358;
    *(uint8_t*)0x7fff001fed6b = t359;
    *(uint8_t*)0x7fff001fed6a = t360;
    *(uint8_t*)0x7fff001fed69 = t361;
    *(uint64_t*)0x7fff001fed68 = v3101;

    // 0x1807b326b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3114;

    // 0x1807b3279: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3127;

    // 0x1807b3284: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3140;

    // 0x1807b32b2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x1807b32bc: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xfe;
    *(uint8_t*)0x7fff001fed43 = 0x80;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x49;
    *(uint64_t*)0x7fff001fed40 = v3197;

    // 0x1807b32cf: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3075;

    // 0x1807b33d3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xddf66e394b19fb06;

    // 0x1807b33e0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3552;

    // 0x1807b33ee: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2987;

    // 0x1807b341d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2716a0ecdd726d78;

    // 0x1807b3424: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3641;

    // 0x1807b34c9: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0xd4;
    *(uint8_t*)0x7fff001fed56 = 0xfc;
    *(uint8_t*)0x7fff001fed55 = 0xd4;
    *(uint8_t*)0x7fff001fed54 = 0xf9;
    *(uint8_t*)0x7fff001fed53 = 0xfb;
    *(uint8_t*)0x7fff001fed52 = 0xb4;
    *(uint8_t*)0x7fff001fed51 = 0xc8;
    *(uint64_t*)0x7fff001fed50 = v3849;

    // 0x1807b34f2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3900;

    // 0x1807b353c: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3987;

    // 0x1807b3588: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b358e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4091;

    // 0x1807b35a0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4108;

    // 0x1807b3699: cmp r11, rax
    *(bytes<0>*)<sym> = t362;

    // 0x1807b36c2: and r14d, r8d
    *(bytes<0>*)<sym> = t363;

    // 0x1807b36cf: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xca;
    *(uint8_t*)0x7fff001fed96 = 0x32;
    *(uint8_t*)0x7fff001fed95 = 0x41;
    *(uint8_t*)0x7fff001fed94 = 0x94;
    *(uint8_t*)0x7fff001fed93 = 0x97;
    *(uint8_t*)0x7fff001fed92 = 0x72;
    *(uint8_t*)0x7fff001fed91 = 0xdc;
    *(uint64_t*)0x7fff001fed90 = v4469;

    // 0x1807b36f0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t364;
    *(uint8_t*)0x7fff001fed9e = t365;
    *(uint8_t*)0x7fff001fed9d = t366;
    *(uint8_t*)0x7fff001fed9c = t367;
    *(uint8_t*)0x7fff001fed9b = t368;
    *(uint8_t*)0x7fff001fed9a = t369;
    *(uint8_t*)0x7fff001fed99 = t370;
    *(uint64_t*)0x7fff001fed98 = v4509;

    // 0x1807b37b0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4730;

    // 0x1807b37db: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4661;

    // 0x1807b3810: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x27c6dc4d527c970d;

    // 0x1807b3844: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4912;

    // 0x1807b3852: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x90;
    *(uint8_t*)0x7fff001fedbe = 0x5a;
    *(uint8_t*)0x7fff001fedbd = 0xc1;
    *(uint8_t*)0x7fff001fedbc = 0xda;
    *(uint8_t*)0x7fff001fedbb = 0x92;
    *(uint8_t*)0x7fff001fedba = 0xf6;
    *(uint8_t*)0x7fff001fedb9 = 0xb4;
    *(uint64_t*)0x7fff001fedb8 = v4941;

    // 0x1807b3924: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t371;
    *(uint8_t*)0x7fff001fede6 = t372;
    *(uint8_t*)0x7fff001fede5 = t373;
    *(uint8_t*)0x7fff001fede4 = t374;
    *(uint8_t*)0x7fff001fede3 = t375;
    *(uint8_t*)0x7fff001fede2 = t376;
    *(uint8_t*)0x7fff001fede1 = t377;
    *(uint64_t*)0x7fff001fede0 = v4758;

    // 0x1807b396f: cmp rax, rcx
    *(bytes<0>*)<sym> = t378;

    // 0x1807b399d: movzx ecx, bl
    *(bytes<0>*)<sym> = t379;
    *(bytes<0>*)<sym> = t380;

    // 0x1807b39a0: and r8d, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x1807b39a3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t382;
    *(uint8_t*)0x7fff001fee16 = t383;
    *(uint8_t*)0x7fff001fee15 = t384;
    *(uint8_t*)0x7fff001fee14 = t385;
    *(uint8_t*)0x7fff001fee13 = t386;
    *(uint8_t*)0x7fff001fee12 = t387;
    *(uint8_t*)0x7fff001fee11 = t388;
    *(uint64_t*)0x7fff001fee10 = v5343;

    // 0x1807b39b1: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t389;
    *(uint8_t*)0x7fff001fedc6 = t390;
    *(uint8_t*)0x7fff001fedc5 = t391;
    *(uint8_t*)0x7fff001fedc4 = t392;
    *(uint8_t*)0x7fff001fedc3 = t393;
    *(uint8_t*)0x7fff001fedc2 = t394;
    *(uint8_t*)0x7fff001fedc1 = t395;
    *(uint64_t*)0x7fff001fedc0 = v5372;

    // 0x1807b3ae5: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5736;

    // 0x1807b3af7: and eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t396;

    // 0x1807b3b4d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t397;
    *(uint8_t*)0x7fff001fee1e = t398;
    *(uint8_t*)0x7fff001fee1d = t399;
    *(uint8_t*)0x7fff001fee1c = t400;
    *(uint8_t*)0x7fff001fee1b = t401;
    *(uint8_t*)0x7fff001fee1a = t402;
    *(uint8_t*)0x7fff001fee19 = t403;
    *(uint64_t*)0x7fff001fee18 = v5782;

    // 0x1807b3b54: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t404;
    *(uint8_t*)0x7fff001fee2e = t405;
    *(uint8_t*)0x7fff001fee2d = t406;
    *(uint8_t*)0x7fff001fee2c = t407;
    *(uint8_t*)0x7fff001fee2b = t408;
    *(uint8_t*)0x7fff001fee2a = t409;
    *(uint8_t*)0x7fff001fee29 = t410;
    *(uint64_t*)0x7fff001fee28 = v5907;

    // 0x1807b3c20: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t411;
    *(uint8_t*)0x7fff001fee0e = t412;
    *(uint8_t*)0x7fff001fee0d = t413;
    *(uint8_t*)0x7fff001fee0c = t414;
    *(uint8_t*)0x7fff001fee0b = t415;
    *(uint8_t*)0x7fff001fee0a = t416;
    *(uint8_t*)0x7fff001fee09 = t417;
    *(uint64_t*)0x7fff001fee08 = v6149;

    // 0x1807b3c3c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t418;
    *(uint8_t*)0x7fff001fee26 = t419;
    *(uint8_t*)0x7fff001fee25 = t420;
    *(uint8_t*)0x7fff001fee24 = t421;
    *(uint8_t*)0x7fff001fee23 = t422;
    *(uint8_t*)0x7fff001fee22 = t423;
    *(uint8_t*)0x7fff001fee21 = t424;
    *(uint64_t*)0x7fff001fee20 = v6191;

    // 0x1807b3d03: cmp eax, edi
    *(bytes<0>*)<sym> = 0xddbb9;

    // 0x1807b3d33: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x1807b3d3c: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x2;

    // 0x1807b3d7c: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b3d87: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t425;
    *(uint8_t*)0x7fff001fee46 = t426;
    *(uint8_t*)0x7fff001fee45 = t427;
    *(uint8_t*)0x7fff001fee44 = t428;
    *(uint8_t*)0x7fff001fee43 = t429;
    *(uint8_t*)0x7fff001fee42 = t430;
    *(uint8_t*)0x7fff001fee41 = t431;
    *(uint64_t*)0x7fff001fee40 = v6584;

    // 0x1807b3d8e: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t432;
    *(uint8_t*)0x7fff001feebe = t433;
    *(uint8_t*)0x7fff001feebd = t434;
    *(uint8_t*)0x7fff001feebc = t435;
    *(uint8_t*)0x7fff001feebb = t436;
    *(uint8_t*)0x7fff001feeba = t437;
    *(uint8_t*)0x7fff001feeb9 = t438;
    *(uint64_t*)0x7fff001feeb8 = v6597;

    // 0x1807b3d96: mov qword ptr [rdx + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t439;
    *(uint8_t*)0x7fff001feefe = t440;
    *(uint8_t*)0x7fff001feefd = t441;
    *(uint8_t*)0x7fff001feefc = t442;
    *(uint8_t*)0x7fff001feefb = t443;
    *(uint8_t*)0x7fff001feefa = t444;
    *(uint8_t*)0x7fff001feef9 = t445;
    *(uint64_t*)0x7fff001feef8 = v6610;

    // 0x1807b3d9d: mov qword ptr [rdx + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t446;
    *(uint8_t*)0x7fff001fef36 = t447;
    *(uint8_t*)0x7fff001fef35 = t448;
    *(uint8_t*)0x7fff001fef34 = t449;
    *(uint8_t*)0x7fff001fef33 = t450;
    *(uint8_t*)0x7fff001fef32 = t451;
    *(uint8_t*)0x7fff001fef31 = t452;
    *(uint64_t*)0x7fff001fef30 = v6226;

    // 0x1807b3da4: mov qword ptr [rdx + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t453;
    *(uint8_t*)0x7fff001fef7e = t454;
    *(uint8_t*)0x7fff001fef7d = t455;
    *(uint8_t*)0x7fff001fef7c = t456;
    *(uint8_t*)0x7fff001fef7b = t457;
    *(uint8_t*)0x7fff001fef7a = t458;
    *(uint8_t*)0x7fff001fef79 = t459;
    *(uint64_t*)0x7fff001fef78 = v6246;

    // 0x1807b3dab: mov qword ptr [rdx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6293;

    // 0x1807b3dbe: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b3ebb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t460;
    *(uint8_t*)0x7fff001fefde = t461;
    *(uint8_t*)0x7fff001fefdd = t462;
    *(uint8_t*)0x7fff001fefdc = t463;
    *(uint8_t*)0x7fff001fefdb = t464;
    *(uint8_t*)0x7fff001fefda = t465;
    *(uint8_t*)0x7fff001fefd9 = t466;
    *(uint64_t*)0x7fff001fefd8 = v6978;

    // 0x1807b3f10: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v7065;

    // 0x1807b3f2c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x6a;
    *(uint64_t*)0x7fff001fefe8 = v7094;

    // 0x1803f79e8: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t467;
```
