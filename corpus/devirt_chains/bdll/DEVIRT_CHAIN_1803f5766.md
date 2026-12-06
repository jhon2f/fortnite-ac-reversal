# Devirtualized pseudocode — chain bdll_1803f5766

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f5766` |
| seed | `0x96a1ecf1b5093c5c` |
| insns_emulated | `4000` |
| expected_insns | `1924` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8a0e206b2d223425` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2803 |
| raw mem_writes | 4120 |
| stmts after lifting | 6923 |
| constant-only writes before fold | 5180 |
| constant-only writes after fold  | 5180 |
| byte-stores coalesced | 242 |
| stmts killed by DCE | 4216 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x8a0e206b2d222d35
   rcx = 0x561b74a1755c5c4e
   rdx = 0x8f119f3881ea0d66
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8a0e206b2d223427
```

## CSE common sub-expressions

```
    t1 = (v2973 + v2247)
    t2 = (v3144 + v3205)
    t3 = (v3402 - v2980)
    t4 = (v3412 + v3404)
    t5 = (v4511 * v3014)
    t6 = (v4517 >> 0x21)
    t7 = (v4528 >> 0x21)
    t8 = -(v4537)
    t9 = (v4539 & v4547)
   t10 = (v4556 - v4526)
   t11 = (v4569 & v4547)
   t12 = zext<?>(v4594)
   t13 = zext<?>(v4611)
   t14 = zext<?>(v4631)
   t15 = zext<?>(v4642)
   t16 = zext<?>(v4650)
   t17 = (v4577 >> 0x3f)
   t18 = (v4665 >> 0x3f)
   t19 = zext<?>(v4674)
   t20 = zext<?>(v4682)
   t21 = concat(extract<63:8>(v4683), (extract<7:0>(v4667) ^ extract<7:0>(v4650)))
   t22 = concat(extract<63:8>(v4683), ((extract<7:0>(v4667) ^ extract<7:0>(v4650)) & extract<7:0>(v4674)))
   t23 = concat(extract<63:8>(v4683), (((extract<7:0>(v4667) ^ extract<7:0>(v4650)) & extract<7:0>(v4674)) ^ extract<7:0>(v4650)))
   t24 = (v4632 << 0x21)
   t25 = (v4706 | v4579)
   t26 = (v4733 ^ v4731)
   t27 = (v4735 * v4731)
   t28 = (v4746 >> 0x3c)
   t29 = (v4755 >> 0x20)
   t30 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
   t31 = (v4773 ^ v4771)
   t32 = (v4775 * v4771)
   t33 = (v4786 >> 0x3c)
   t34 = (v4795 >> 0x20)
   t35 = (v4797 >> (zext<64>(extract<7:0>(v4788)) & 0x3f))
   t36 = (v4764 ^ v4742)
   t37 = (v4811 * v4731)
   t38 = (v4804 ^ v4782)
   t39 = (v4822 * v4771)
   t40 = (v4829 ^ v4818)
   t41 = (v4840 ^ v4833)
   t42 = (v4851 ^ v4849)
   t43 = (v4853 * v4849)
   t44 = (v4864 >> 0x3c)
   t45 = (v4873 >> 0x20)
   t46 = (v4875 >> (zext<64>(extract<7:0>(v4866)) & 0x3f))
   t47 = (v4882 ^ v4860)
   t48 = (v4889 * v4849)
   t49 = (v4896 ^ v4818)
   t50 = (v4907 ^ v4900)
   t51 = (v4909 | v4842)
   t52 = (v4713 ^ v4923)
   t53 = (v4925 * v4923)
   t54 = (v4936 >> 0x3c)
   t55 = (v4945 >> 0x20)
   t56 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
   t57 = (v4954 ^ v4932)
   t58 = (v4961 * v4923)
   t59 = (v4968 ^ v4818)
   t60 = (v4979 ^ v4972)
   t61 = (v4981 | v4916)
   t62 = concat(extract<63:8>(v4683), ~((((extract<7:0>(v4667) ^ extract<7:0>(v4650)) & extract<7:0>(v4674)) ^ extract<7:0>(v4650))))
   t63 = concat(extract<63:8>(v4988), ((v4993 == 0) ? 0x1 : 0x0))
   t64 = concat(extract<63:8>(v4988), (((v4993 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4667) ^ extract<7:0>(v4650)) & extract<7:0>(v4674)) ^ extract<7:0>(v4650)))))
   t65 = concat(extract<63:8>(v4667), (extract<7:0>(v4667) ^ (((v4993 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4667) ^ extract<7:0>(v4650)) & extract<7:0>(v4674)) ^ extract<7:0>(v4650))))))
   t66 = concat(extract<63:8>(v4667), ((extract<7:0>(v4667) ^ (((v4993 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4667) ^ extract<7:0>(v4650)) & extract<7:0>(v4674)) ^ extract<7:0>(v4650))))) & extract<7:0>(v4674)))
   t67 = concat(extract<63:8>(v4667), (((extract<7:0>(v4667) ^ (((v4993 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4667) ^ extract<7:0>(v4650)) & extract<7:0>(v4674)) ^ extract<7:0>(v4650))))) & extract<7:0>(v4674)) ^ (((v4993 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4667) ^ extract<7:0>(v4650)) & extract<7:0>(v4674)) ^ extract<7:0>(v4650))))))
   t68 = zext<?>(v5028)
   t69 = (v4446 * v5029)
   t70 = (v5042 + v4486)
   t71 = (v5046 - v5066)
   t72 = (v5483 * v5029)
   t73 = (v5526 + v5512)
   t74 = (v5530 - v5522)
   t75 = (v6426 ^ v6422)
   t76 = (v6428 * v6422)
   t77 = (v6439 >> 0x3c)
   t78 = (v6448 >> 0x20)
   t79 = (v6450 >> (zext<64>(extract<7:0>(v6441)) & 0x3f))
   t80 = (v6457 ^ v6435)
   t81 = (v6472 * v6422)
   t82 = (v6485 ^ v6483)
   t83 = (v6489 * v6483)
   t84 = (v6500 >> 0x3c)
   t85 = (v6509 >> 0x20)
   t86 = (v6511 >> (zext<64>(extract<7:0>(v6502)) & 0x3f))
   t87 = (v6518 ^ v6496)
   t88 = (v6525 * v6483)
   t89 = (v6479 ^ v6532)
   t90 = (v6543 ^ v6536)
   t91 = (v6424 ^ v6552)
   t92 = (v6554 * v6552)
   t93 = (v6565 >> 0x3c)
   t94 = (v6574 >> 0x20)
   t95 = (v6576 >> (zext<64>(extract<7:0>(v6567)) & 0x3f))
   t96 = (v6583 ^ v6561)
   t97 = (v6590 * v6552)
   t98 = (v6597 ^ v6532)
   t99 = (v6610 ^ v6608)
  t100 = (v6614 * v6608)
  t101 = (v6625 >> 0x3c)
  t102 = (v6634 >> 0x20)
  t103 = (v6636 >> (zext<64>(extract<7:0>(v6627)) & 0x3f))
  t104 = (v6650 ^ v6601)
  t105 = (v6652 | v6545)
  t106 = (v6643 ^ v6621)
  t107 = (v6666 * v6608)
  t108 = (v6673 ^ v6532)
  t109 = (v6684 ^ v6677)
  t110 = concat(extract<63:8>(v6744), 0x0)
  t111 = (v6686 | v6659)
  t112 = concat(0x0, ((v6809 == 1) ? 0x1 : 0x0))
  t113 = (v6817 ^ v6819)
  t114 = (v6821 * v6819)
  t115 = (v6832 >> 0x3c)
  t116 = (v6841 >> 0x20)
  t117 = (v6843 >> (zext<64>(extract<7:0>(v6834)) & 0x3f))
  t118 = (v6850 ^ v6828)
  t119 = (v6857 * v6819)
  t120 = (v6864 ^ v6532)
  t121 = (v6886 - v6757)
  t122 = (v6912 + v6904)
  t123 = (v6979 ^ v6975)
  t124 = (v6981 * v6975)
  t125 = (v6992 >> 0x3c)
  t126 = (v7001 >> 0x20)
  t127 = (v7003 >> (zext<64>(extract<7:0>(v6994)) & 0x3f))
  t128 = (v7019 ^ v7017)
  t129 = (v7021 * v7017)
  t130 = (v7032 >> 0x3c)
  t131 = (v7041 >> 0x20)
  t132 = (v7043 >> (zext<64>(extract<7:0>(v7034)) & 0x3f))
  t133 = (v7010 ^ v6988)
  t134 = (v7057 * v6975)
  t135 = (v7050 ^ v7028)
  t136 = (v7068 * v7017)
  t137 = (v7075 ^ v7064)
  t138 = (v7128 ^ v7126)
  t139 = (v7130 * v7126)
  t140 = (v7141 >> 0x3c)
  t141 = (v7150 >> 0x20)
  t142 = (v7152 >> (zext<64>(extract<7:0>(v7143)) & 0x3f))
  t143 = (v7159 ^ v7137)
  t144 = (v7183 * v7126)
  t145 = (v7190 ^ v7064)
  t146 = concat(0x0, ((v7209 == 1) ? 0x1 : 0x0))
  t147 = (v7219 ^ v7217)
  t148 = (v7221 * v7217)
  t149 = (v7232 >> 0x3c)
  t150 = (v7241 >> 0x20)
  t151 = (v7243 >> (zext<64>(extract<7:0>(v7234)) & 0x3f))
  t152 = (v7250 ^ v7228)
  t153 = (v7272 * v7217)
  t154 = (v7279 ^ v7064)
  t155 = concat(0x3da44d0d44a551, ((v7298 == 1) ? 0x1 : 0x0))
  t156 = (v6977 ^ v7306)
  t157 = (v7308 * v7306)
  t158 = (v7319 >> 0x3c)
  t159 = (v7328 >> 0x20)
  t160 = (v7330 >> (zext<64>(extract<7:0>(v7321)) & 0x3f))
  t161 = (v7337 ^ v7315)
  t162 = (v7344 * v7306)
  t163 = (v7351 ^ v7064)
  t164 = (v7355 - v6464)
  t165 = (v7402 + v7394)
  t166 = concat(0x0, (((v7209 == 1) ? 0x1 : 0x0) & ((v7120 == 1) ? 0x1 : 0x0)))
  t167 = concat(0x0, ((((v7209 == 1) ? 0x1 : 0x0) & ((v7120 == 1) ? 0x1 : 0x0)) & ((v7298 == 1) ? 0x1 : 0x0)))
  t168 = zext<?>(v7461)
  t169 = (v7514 * v3014)
  t170 = concat(extract<63:8>(v7315), 0xec)
  t171 = concat(extract<63:8>(v7315), 0xed)
  t172 = concat(extract<63:8>(v7394), ((v6809 == 0) ? 0x1 : 0x0))
  t173 = concat(extract<63:8>(v7394), (((v6809 == 0) ? 0x1 : 0x0) | 0x1))
  t174 = concat(extract<63:8>(v7394), ((((v6809 == 0) ? 0x1 : 0x0) | 0x1) & 0xed))
  t175 = concat(extract<63:8>(v7547), ~(v5027))
  t176 = concat(extract<63:8>(v7547), (~(v5027) | 0x1))
  t177 = concat(extract<63:8>(v7547), ((~(v5027) | 0x1) & ((((v6809 == 0) ? 0x1 : 0x0) | 0x1) & 0xed)))
  t178 = zext<?>(v7566)
  t179 = (v7516 * v7569)
  t180 = (v7576 + v4513)
  t181 = (v7629 + v7627)
  t182 = (v7629 + v7673)
  t183 = (v8629 + v8572)
  t184 = (v8572 - v8657)
  t185 = (v8784 + v8794)
  t186 = (v8790 + v8794)
  t187 = (v8566 + v8824)
  t188 = (v8848 - v8824)
  t189 = (v9301 * v9281)
  t190 = concat(0x4b6e3e5c242466, ((v7298 == 1) ? 0x1 : 0x0))
  t191 = concat(0x4b6e3e5c242466, (((v7298 == 1) ? 0x1 : 0x0) & ((v7120 == 1) ? 0x1 : 0x0)))
  t192 = concat(0x4b6e3e5c242466, ((((v7298 == 1) ? 0x1 : 0x0) & ((v7120 == 1) ? 0x1 : 0x0)) & ((v7209 == 1) ? 0x1 : 0x0)))
  t193 = zext<?>(v9724)
  t194 = (v9915 - v9891)
  t195 = (v9935 + v9933)
  t196 = (v10354 + v10224)
  t197 = (v10362 - v10241)
  t198 = (v10364 + v8884)
  t199 = (v11068 + v10518)
  t200 = (v11083 - v10222)
  t201 = (v11096 - v10600)
  t202 = (v11112 - v11012)
  t203 = (v11128 + v11120)
  t204 = (v11075 - v11925)
  t205 = (v11943 + v11935)
  t206 = (v11993 - v12030)
  t207 = (v12073 >> 0x26)
  t208 = (v12071 + 0x8)
  t209 = (v12082 & v11969)
  t210 = zext<?>(v12105)
  t211 = (v12106 << 0x26)
  t212 = (v12114 | v12090)
  t213 = (v12203 - v11961)
  t214 = (v12217 - v11961)
  t215 = (v13679 - v12602)
  t216 = (v13681 - v13663)
  t217 = (v14519 ^ v14515)
  t218 = (v14521 * v14515)
  t219 = (v14532 >> 0x3c)
  t220 = (v14541 >> 0x20)
  t221 = (v14543 >> (zext<64>(extract<7:0>(v14534)) & 0x3f))
  t222 = (v14559 ^ v14557)
  t223 = (v14561 * v14557)
  t224 = (v14572 >> 0x3c)
  t225 = (v14581 >> 0x20)
  t226 = (v14583 >> (zext<64>(extract<7:0>(v14574)) & 0x3f))
  t227 = (v14550 ^ v14528)
  t228 = (v14597 * v14515)
  t229 = (v14590 ^ v14568)
  t230 = (v14608 * v14557)
  t231 = (v14615 ^ v14604)
  t232 = concat(0xe62a955ac96254, ((v14662 == 1) ? 0x1 : 0x0))
  t233 = (v14672 ^ v14670)
  t234 = (v14676 * v14670)
  t235 = (v14687 >> 0x3c)
  t236 = (v14696 >> 0x20)
  t237 = (v14698 >> (zext<64>(extract<7:0>(v14689)) & 0x3f))
  t238 = (v14705 ^ v14683)
  t239 = (v14729 * v14670)
  t240 = (v14736 ^ v14604)
  t241 = concat(0x0, ((v14762 == 1) ? 0x1 : 0x0))
  t242 = (v14775 ^ v14773)
  t243 = (v14777 * v14773)
  t244 = (v14788 >> 0x3c)
  t245 = (v14797 >> 0x20)
  t246 = (v14799 >> (zext<64>(extract<7:0>(v14790)) & 0x3f))
  t247 = (v14806 ^ v14784)
  t248 = (v14813 * v14773)
  t249 = zext<?>(v14824)
  t250 = concat(extract<63:8>(v14825), (((v14662 == 1) ? 0x1 : 0x0) & ((v14762 == 1) ? 0x1 : 0x0)))
  t251 = concat(extract<63:8>(v14825), 0x0)
  t252 = (v14820 ^ v14604)
  t253 = concat(0x0, ((v14863 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v14873)
  t255 = (v14885 ^ v14883)
  t256 = (v14887 * v14883)
  t257 = (v14898 >> 0x3c)
  t258 = (v14907 >> 0x20)
  t259 = (v14909 >> (zext<64>(extract<7:0>(v14900)) & 0x3f))
  t260 = (v14916 ^ v14894)
  t261 = (v14923 * v14883)
  t262 = (v14930 ^ v14604)
  t263 = (v14952 - v14429)
  t264 = (v14978 + v14970)
  t265 = (v15549 - v15541)
  t266 = (v15571 - v15559)
  t267 = (v15591 - v15559)
  t268 = (v15621 - v15559)
  t269 = zext<?>(v15657)
  t270 = (v15662 | v15660)
  t271 = (v15660 + v15658)
  t272 = -(v15664)
  t273 = (v15679 + v15658)
  t274 = (v15687 + 0x1ff)
  t275 = concat(0x0, (((~(v15712) & ~(v15716)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v15728)
  t277 = (v15695 & v15737)
  t278 = (v15729 << 0x26)
  t279 = (v15739 | v15746)
  t280 = (v15760 * v15753)
  t281 = (v15753 - v15541)
  t282 = (v15766 - v15559)
  t283 = (v15762 - v15541)
  t284 = (v15782 - v15559)
  t285 = (v15559 + v15541)
  t286 = (v16804 - v16776)
  t287 = (v17617 - v17539)
  t288 = (v17666 - v17546)
  t289 = (v17668 - v17662)
  t290 = (v17690 - v17546)
  t291 = (v17692 - v17662)
  t292 = (v17904 - v17880)
  t293 = (v17906 - v17898)
  t294 = (v17902 >> 0x3b)
  t295 = (v18005 * v17998)
  t296 = (v17998 - v17880)
  t297 = (v18011 - v17898)
  t298 = (v18007 - v17880)
  t299 = (v18027 - v17898)
  t300 = (v18206 - v10241)
  t301 = (v18223 + v10407)
  t302 = zext<?>(v18317)
  t303 = concat(extract<63:8>(v18318), (((v14863 == 1) ? 0x1 : 0x0) & ((v14662 == 1) ? 0x1 : 0x0)))
  t304 = concat(extract<63:8>(v18318), 0x0)
  t305 = zext<?>(v18345)
  t306 = zext<?>(v18373)
  t307 = (v18569 + v18561)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2056)
  t323 = extract<55:48>(v2056)
  t324 = extract<47:40>(v2056)
  t325 = extract<39:32>(v2056)
  t326 = extract<31:24>(v2056)
  t327 = extract<23:16>(v2056)
  t328 = extract<15:8>(v2056)
  t329 = extract<63:56>(v2048)
  t330 = extract<55:48>(v2048)
  t331 = extract<47:40>(v2048)
  t332 = extract<39:32>(v2048)
  t333 = extract<31:24>(v2048)
  t334 = extract<23:16>(v2048)
  t335 = extract<15:8>(v2048)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v2055)
  t344 = extract<55:48>(v2055)
  t345 = extract<47:40>(v2055)
  t346 = extract<39:32>(v2055)
  t347 = extract<31:24>(v2055)
  t348 = extract<23:16>(v2055)
  t349 = extract<15:8>(v2055)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2247)
  t365 = extract<55:48>(v2247)
  t366 = extract<47:40>(v2247)
  t367 = extract<39:32>(v2247)
  t368 = extract<31:24>(v2247)
  t369 = extract<23:16>(v2247)
  t370 = extract<15:8>(v2247)
  t371 = extract<63:56>(v2058)
  t372 = extract<55:48>(v2058)
  t373 = extract<47:40>(v2058)
  t374 = extract<39:32>(v2058)
  t375 = extract<31:24>(v2058)
  t376 = extract<23:16>(v2058)
  t377 = extract<15:8>(v2058)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2057)
  t386 = extract<55:48>(v2057)
  t387 = extract<47:40>(v2057)
  t388 = extract<39:32>(v2057)
  t389 = extract<31:24>(v2057)
  t390 = extract<23:16>(v2057)
  t391 = extract<15:8>(v2057)
  t392 = extract<63:56>(v3014)
  t393 = extract<55:48>(v3014)
  t394 = extract<47:40>(v3014)
  t395 = extract<39:32>(v3014)
  t396 = extract<31:24>(v3014)
  t397 = extract<23:16>(v3014)
  t398 = extract<15:8>(v3014)
  t399 = extract<63:56>(v3027)
  t400 = extract<55:48>(v3027)
  t401 = extract<47:40>(v3027)
  t402 = extract<39:32>(v3027)
  t403 = extract<31:24>(v3027)
  t404 = extract<23:16>(v3027)
  t405 = extract<15:8>(v3027)
  t406 = extract<63:56>(v3053)
  t407 = extract<55:48>(v3053)
  t408 = extract<47:40>(v3053)
  t409 = extract<39:32>(v3053)
  t410 = extract<31:24>(v3053)
  t411 = extract<23:16>(v3053)
  t412 = extract<15:8>(v3053)
  t413 = extract<63:56>(v3066)
  t414 = extract<55:48>(v3066)
  t415 = extract<47:40>(v3066)
  t416 = extract<39:32>(v3066)
  t417 = extract<31:24>(v3066)
  t418 = extract<23:16>(v3066)
  t419 = extract<15:8>(v3066)
  t420 = extract<63:56>(v3092)
  t421 = extract<55:48>(v3092)
  t422 = extract<47:40>(v3092)
  t423 = extract<39:32>(v3092)
  t424 = extract<31:24>(v3092)
  t425 = extract<23:16>(v3092)
  t426 = extract<15:8>(v3092)
  t427 = extract<63:56>(v3220)
  t428 = extract<55:48>(v3220)
  t429 = extract<47:40>(v3220)
  t430 = extract<39:32>(v3220)
  t431 = extract<31:24>(v3220)
  t432 = extract<23:16>(v3220)
  t433 = extract<15:8>(v3220)
  t434 = extract<63:56>(v4513)
  t435 = extract<55:48>(v4513)
  t436 = extract<47:40>(v4513)
  t437 = extract<39:32>(v4513)
  t438 = extract<31:24>(v4513)
  t439 = extract<23:16>(v4513)
  t440 = extract<15:8>(v4513)
  t441 = (v4579 - v4549)
  t442 = (extract<31:0>(v4519) + zext<?>(v4588))
  t443 = (v4549 - 0x1)
  t444 = ((v4594 + 0xffffffff) + zext<?>(v4605))
  t445 = (v4611 - extract<31:0>(v4530))
  t446 = (v4631 >> 0x1e)
  t447 = (v4642 & 0x1)
  t448 = (extract<31:0>(v4658) ^ extract<31:0>(v4667))
  t449 = extract<31:0>(v4667)
  t450 = (((extract<7:0>(v4667) ^ (((v4993 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4667) ^ extract<7:0>(v4650)) & extract<7:0>(v4674)) ^ extract<7:0>(v4650))))) & extract<7:0>(v4674)) ^ (((v4993 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4667) ^ extract<7:0>(v4650)) & extract<7:0>(v4674)) ^ extract<7:0>(v4650)))))
  t451 = zext<?>(v5027)
  t452 = extract<63:56>(v5029)
  t453 = extract<55:48>(v5029)
  t454 = extract<47:40>(v5029)
  t455 = extract<39:32>(v5029)
  t456 = extract<31:24>(v5028)
  t457 = extract<23:16>(v5028)
  t458 = extract<15:8>(v5028)
  t459 = ((v6809 == 0) ? 0x1 : 0x0)
  t460 = extract<63:56>(v6868)
  t461 = extract<55:48>(v6868)
  t462 = extract<47:40>(v6868)
  t463 = extract<39:32>(v6868)
  t464 = extract<31:24>(v6868)
  t465 = extract<23:16>(v6868)
  t466 = extract<15:8>(v6868)
  t467 = (v7105 - v7112)
  t468 = ((v7120 == 1) ? 0x1 : 0x0)
  t469 = (v7194 - v7201)
  t470 = (v7283 - v7290)
  t471 = ((((v7209 == 1) ? 0x1 : 0x0) & ((v7120 == 1) ? 0x1 : 0x0)) & ((v7298 == 1) ? 0x1 : 0x0))
  t472 = zext<?>(v7460)
  t473 = ((~(v5027) | 0x1) & ((((v6809 == 0) ? 0x1 : 0x0) | 0x1) & 0xed))
  t474 = zext<?>(v7565)
  t475 = extract<63:56>(v7580)
  t476 = extract<55:48>(v7580)
  t477 = extract<47:40>(v7580)
  t478 = extract<39:32>(v7580)
  t479 = extract<31:24>(v7580)
  t480 = extract<23:16>(v7580)
  t481 = extract<15:8>(v7580)
  t482 = extract<63:56>(v8884)
  t483 = extract<55:48>(v8884)
  t484 = extract<47:40>(v8884)
  t485 = extract<39:32>(v8884)
  t486 = extract<31:24>(v8884)
  t487 = extract<23:16>(v8884)
  t488 = extract<15:8>(v8884)
  t489 = ((((v7298 == 1) ? 0x1 : 0x0) & ((v7120 == 1) ? 0x1 : 0x0)) & ((v7209 == 1) ? 0x1 : 0x0))
  t490 = zext<?>(v9723)
  t491 = extract<63:56>(v9345)
  t492 = extract<55:48>(v9345)
  t493 = extract<47:40>(v9345)
  t494 = extract<39:32>(v9345)
  t495 = extract<31:24>(v9345)
  t496 = extract<23:16>(v9345)
  t497 = extract<15:8>(v9345)
  t498 = extract<63:56>(v10182)
  t499 = extract<55:48>(v10182)
  t500 = extract<47:40>(v10182)
  t501 = extract<39:32>(v10182)
  t502 = extract<31:24>(v10182)
  t503 = extract<23:16>(v10182)
  t504 = extract<15:8>(v10182)
  t505 = extract<63:56>(v10224)
  t506 = extract<55:48>(v10224)
  t507 = extract<47:40>(v10224)
  t508 = extract<39:32>(v10224)
  t509 = extract<31:24>(v10224)
  t510 = extract<23:16>(v10224)
  t511 = extract<15:8>(v10224)
  t512 = extract<63:56>(v10434)
  t513 = extract<55:48>(v10434)
  t514 = extract<47:40>(v10434)
  t515 = extract<39:32>(v10434)
  t516 = extract<31:24>(v10434)
  t517 = extract<23:16>(v10434)
  t518 = extract<15:8>(v10434)
  t519 = extract<63:56>(v10453)
  t520 = extract<55:48>(v10453)
  t521 = extract<47:40>(v10453)
  t522 = extract<39:32>(v10453)
  t523 = extract<31:24>(v10453)
  t524 = extract<23:16>(v10453)
  t525 = extract<15:8>(v10453)
  t526 = extract<63:56>(v10479)
  t527 = extract<55:48>(v10479)
  t528 = extract<47:40>(v10479)
  t529 = extract<39:32>(v10479)
  t530 = extract<31:24>(v10479)
  t531 = extract<23:16>(v10479)
  t532 = extract<15:8>(v10479)
  t533 = extract<63:56>(v10492)
  t534 = extract<55:48>(v10492)
  t535 = extract<47:40>(v10492)
  t536 = extract<39:32>(v10492)
  t537 = extract<31:24>(v10492)
  t538 = extract<23:16>(v10492)
  t539 = extract<15:8>(v10492)
  t540 = extract<63:56>(v10518)
  t541 = extract<55:48>(v10518)
  t542 = extract<47:40>(v10518)
  t543 = extract<39:32>(v10518)
  t544 = extract<31:24>(v10518)
  t545 = extract<23:16>(v10518)
  t546 = extract<15:8>(v10518)
  t547 = extract<63:56>(v10557)
  t548 = extract<55:48>(v10557)
  t549 = extract<47:40>(v10557)
  t550 = extract<39:32>(v10557)
  t551 = extract<31:24>(v10557)
  t552 = extract<23:16>(v10557)
  t553 = extract<15:8>(v10557)
  t554 = extract<63:56>(v12052)
  t555 = extract<55:48>(v12052)
  t556 = extract<47:40>(v12052)
  t557 = extract<39:32>(v12052)
  t558 = extract<31:24>(v12052)
  t559 = extract<23:16>(v12052)
  t560 = extract<15:8>(v12052)
  t561 = (v12090 - 0x8)
  t562 = (extract<31:0>(v12075) + zext<?>(v12099))
  t563 = extract<63:56>(v12121)
  t564 = extract<55:48>(v12121)
  t565 = extract<47:40>(v12121)
  t566 = extract<39:32>(v12121)
  t567 = extract<31:24>(v12121)
  t568 = extract<23:16>(v12121)
  t569 = extract<15:8>(v12121)
  t570 = (v14647 - v14654)
  t571 = ((v14662 == 1) ? 0x1 : 0x0)
  t572 = (v14740 - v14747)
  t573 = extract<31:0>(v14764)
  t574 = extract<31:0>(v14664)
  t575 = (v14841 - v14848)
  t576 = extract<31:0>(v14871)
  t577 = extract<63:56>(v14934)
  t578 = extract<55:48>(v14934)
  t579 = extract<47:40>(v14934)
  t580 = extract<39:32>(v14934)
  t581 = extract<31:24>(v14934)
  t582 = extract<23:16>(v14934)
  t583 = extract<15:8>(v14934)
  t584 = extract<31:0>(v10224)
  t585 = (v15658 - v15671)
  t586 = (v15671 - v15695)
  t587 = (extract<31:0>(v15718) - zext<?>(v15722))
  t588 = extract<63:56>(v15906)
  t589 = extract<55:48>(v15906)
  t590 = extract<47:40>(v15906)
  t591 = extract<39:32>(v15906)
  t592 = extract<31:24>(v15906)
  t593 = extract<23:16>(v15906)
  t594 = extract<15:8>(v15906)
  t595 = extract<63:56>(v17417)
  t596 = extract<55:48>(v17417)
  t597 = extract<47:40>(v17417)
  t598 = extract<39:32>(v17417)
  t599 = extract<31:24>(v17417)
  t600 = extract<23:16>(v17417)
  t601 = extract<15:8>(v17417)
  t602 = extract<63:56>(v18227)
  t603 = extract<55:48>(v18227)
  t604 = extract<47:40>(v18227)
  t605 = extract<39:32>(v18227)
  t606 = extract<31:24>(v18227)
  t607 = extract<23:16>(v18227)
  t608 = extract<15:8>(v18227)
  t609 = extract<31:0>(v18338)
  t610 = extract<63:56>(v18868)
  t611 = extract<55:48>(v18868)
  t612 = extract<47:40>(v18868)
  t613 = extract<39:32>(v18868)
  t614 = extract<31:24>(v18868)
  t615 = extract<23:16>(v18868)
  t616 = extract<15:8>(v18868)
  t617 = extract<63:56>(v18826)
  t618 = extract<55:48>(v18826)
  t619 = extract<47:40>(v18826)
  t620 = extract<39:32>(v18826)
  t621 = extract<31:24>(v18826)
  t622 = extract<23:16>(v18826)
  t623 = extract<15:8>(v18826)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801bc0c1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e9d3ad: mov rbp, rsp
    rbp = v2783;

    // 0x180e9d3b7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180e9d3bf: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x180e9d400: mov r13, rax
    r13 = v2851;

    // 0x180e9d406: mov rcx, r13
    rcx = v2855;

    // 0x180e9d420: add rdx, rsi
    rdx = v2887;

    // 0x180e9d476: add rcx, qword ptr [r12 + 0xf0]
    rcx = t1;

    // 0x180e9d47e: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x180e9d489: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180e9d495: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180e9d4a1: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180e9d4bf: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180e9d4ce: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180e9d4dd: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180e9d4ec: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180e9d519: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x180e9d528: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x180e9d57e: add r8, rsi
    r8 = t2;

    // 0x180e9d5a0: mov r9, r8
    r9 = v3260;

    // 0x180e9d5a7: mov rsi, r13
    rsi = v2855;

    // 0x180e9d5ad: sub rsi, rdi
    rsi = v3277;

    // 0x180e9d5c0: add rdx, rdi
    rdx = v3303;

    // 0x180e9d5c7: add rdx, r8
    rdx = v3311;

    // 0x180e9d605: add rdi, r8
    rdi = v3377;

    // 0x180e9d616: mov rdx, rax
    rdx = v2851;

    // 0x180e9d619: sub rdx, rcx
    rdx = t3;

    // 0x180e9d626: add rsi, rdx
    rsi = t4;

    // 0x180e9d62d: add rsi, rcx
    rsi = v2980;

    // 0x180e9d64b: mov r9, r11
    r9 = v2807;

    // 0x180e9d652: mov rdx, r13
    rdx = v2855;

    // 0x180e9d674: add rcx, rsi
    rcx = v3506;

    // 0x180e9d677: sub rax, r8
    rax = v2851;

    // 0x180e9d6b4: mov r10, r8
    r10 = v3436;

    // 0x180e9d6c7: mov r9, r11
    r9 = v3534;

    // 0x180e9d6ca: sub r9, r10
    r9 = v3614;

    // 0x180e9d707: or r11, r9
    r11 = v3649;

    // 0x180e9d714: mov r9, r11
    r9 = v3718;

    // 0x180e9d717: mov rbx, r11
    rbx = v3718;

    // 0x180e9d71a: xor r9, r14
    r9 = v3725;

    // 0x180e9d721: mov rcx, r9
    rcx = v3738;

    // 0x180e9d728: mov r8, r9
    r8 = v3738;

    // 0x180e9d73c: mov rax, r11
    rax = v3718;

    // 0x180e9d73f: xor rax, r10
    rax = v3767;

    // 0x180e9d746: mov rcx, rax
    rcx = v3778;

    // 0x180e9d74d: mov r11, rax
    r11 = v3778;

    // 0x180e9d768: mov rax, r11
    rax = v3821;

    // 0x180e9d782: mov r10, rbx
    r10 = v3729;

    // 0x180e9d785: mov r14, rbx
    r14 = v3729;

    // 0x180e9d78f: xor r10, r8
    r10 = v3847;

    // 0x180e9d796: mov rcx, r10
    rcx = v3871;

    // 0x180e9d79d: mov r11, r10
    r11 = v3871;

    // 0x180e9d7c4: or rcx, r9
    rcx = v3840;

    // 0x180e9d7db: mov r9, r14
    r9 = v3851;

    // 0x180e9d7de: xor r9, r8
    r9 = v3965;

    // 0x180e9d7e5: mov rcx, r9
    rcx = v3976;

    // 0x180e9d7ec: mov r10, r9
    r10 = v3976;

    // 0x180e9d822: imul rdi, rax
    rdi = v3587;

    // 0x180e9d829: mov rcx, r13
    rcx = v2855;

    // 0x180e9d83c: mov r13, qword ptr [rbp - 0x70]
    r13 = v2805;

    // 0x180e9d864: mov rax, rcx
    rax = v4087;

    // 0x180e9d87a: sub rcx, r14
    rcx = v4087;

    // 0x180e9d87d: add r14, rsi
    r14 = v4107;

    // 0x180e9d880: mov rax, rdx
    rax = v4148;

    // 0x180e9d883: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3690;

    // 0x180e9d88a: add rax, rax
    rax = v4185;

    // 0x180e9d891: mov r8, rsi
    r8 = v4200;

    // 0x180e9d894: sub rsi, rax
    rsi = v4200;

    // 0x180e9d89c: mov r9, rdx
    r9 = v4148;

    // 0x180e9d8af: mov rax, rdi
    rax = v4183;

    // 0x180e9d8b6: mov r11, rax
    r11 = v4236;

    // 0x180e9d8bd: mov rax, rdx
    rax = v4148;

    // 0x180e9d8c4: mov rbx, rdi
    rbx = v4183;

    // 0x180e9d8e7: or rax, rsi
    rax = v4315;

    // 0x180e9d8f4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2807;

    // 0x180e9d90f: sub r11, rax
    r11 = v4365;

    // 0x180e9d916: add r11, rax
    r11 = v4345;

    // 0x180e9d919: mov rdi, r13
    rdi = v4097;

    // 0x180e9d958: mov r15, qword ptr [rbp - 0x10]
    r15 = v3558;

    // 0x180e9d96c: mov rax, qword ptr [rbp - 0x50]
    rax = v4047;

    // 0x180e9d970: imul rax, r15
    rax = v4486;

    // 0x180e9d982: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t5;

    // 0x180e9d98a: mov rdx, rdi
    rdx = v4513;

    // 0x180e9d98d: shr rdx, 0x21
    rdx = t6;

    // 0x180e9d991: mov rax, qword ptr [rbp - 0xc8]
    rax = v3092;

    // 0x180e9d998: mov rsi, rax
    rsi = v4526;

    // 0x180e9d99b: shr rsi, 0x21
    rsi = t7;

    // 0x180e9d99f: mov r8, rax
    r8 = v4526;

    // 0x180e9d9a2: neg r8
    r8 = t8;

    // 0x180e9d9af: and r8, r9
    r8 = t9;

    // 0x180e9d9b2: mov r10, rdi
    r10 = v4513;

    // 0x180e9d9bc: sub r10, rax
    r10 = t10;

    // 0x180e9d9bf: mov rbx, rax
    rbx = v4526;

    // 0x180e9d9c2: and r10, r9
    r10 = t11;

    // 0x180e9d9c8: adc edx, 0
    rdx = t12;

    // 0x180e9d9cf: adc edx, -1
    rdx = t13;

    // 0x180e9d9d6: sub edx, esi
    rdx = t14;

    // 0x180e9d9d8: mov ecx, edx
    rcx = t14;

    // 0x180e9d9da: shr ecx, 0x1e
    rcx = t15;

    // 0x180e9d9dd: and ecx, 1
    rcx = t16;

    // 0x180e9d9e0: shr rbx, 0x3f
    rbx = t17;

    // 0x180e9d9e4: mov r8, rdi
    r8 = v4513;

    // 0x180e9d9e7: shr r8, 0x3f
    r8 = t18;

    // 0x180e9d9eb: xor ebx, r8d
    rbx = t19;

    // 0x180e9d9ee: mov r14d, r8d
    r14 = t20;

    // 0x180e9d9f1: xor r14b, cl
    r14 = t21;

    // 0x180e9d9f4: and r14b, bl
    r14 = t22;

    // 0x180e9d9f7: xor r14b, cl
    r14 = t23;

    // 0x180e9d9fa: shl rdx, 0x21
    rdx = t24;

    // 0x180e9d9fe: or rdx, r10
    rdx = t25;

    // 0x180e9da12: mov rsi, rdx
    rsi = v4713;

    // 0x180e9da15: xor rsi, r12
    rsi = t26;

    // 0x180e9da18: imul rsi, r12
    rsi = t27;

    // 0x180e9da1c: mov rcx, rsi
    rcx = v4742;

    // 0x180e9da1f: shr rcx, 0x3c
    rcx = t28;

    // 0x180e9da23: mov rdi, rsi
    rdi = v4742;

    // 0x180e9da26: shr rdi, 0x20
    rdi = t29;

    // 0x180e9da2a: shr rdi, cl
    rdi = t30;

    // 0x180e9da37: mov rax, rdx
    rax = v4713;

    // 0x180e9da3a: xor rax, r10
    rax = t31;

    // 0x180e9da3d: imul rax, r10
    rax = t32;

    // 0x180e9da41: mov rcx, rax
    rcx = v4782;

    // 0x180e9da44: shr rcx, 0x3c
    rcx = t33;

    // 0x180e9da48: mov r11, rax
    r11 = v4782;

    // 0x180e9da4b: shr r11, 0x20
    r11 = t34;

    // 0x180e9da4f: shr r11, cl
    r11 = t35;

    // 0x180e9da52: xor rdi, rsi
    rdi = t36;

    // 0x180e9da55: imul rdi, r12
    rdi = t37;

    // 0x180e9da59: xor r11, rax
    r11 = t38;

    // 0x180e9da5c: imul r11, r10
    r11 = t39;

    // 0x180e9da60: xor r11, rdi
    r11 = t40;

    // 0x180e9da6d: xor rax, r11
    rax = t41;

    // 0x180e9da7a: mov r10, rdx
    r10 = v4713;

    // 0x180e9da7d: xor r10, rsi
    r10 = t42;

    // 0x180e9da80: imul r10, rsi
    r10 = t43;

    // 0x180e9da84: mov rcx, r10
    rcx = v4860;

    // 0x180e9da87: shr rcx, 0x3c
    rcx = t44;

    // 0x180e9da8b: mov r11, r10
    r11 = v4860;

    // 0x180e9da8e: shr r11, 0x20
    r11 = t45;

    // 0x180e9da92: shr r11, cl
    r11 = t46;

    // 0x180e9da95: xor r11, r10
    r11 = t47;

    // 0x180e9da98: imul r11, rsi
    r11 = t48;

    // 0x180e9da9c: xor r11, rdi
    r11 = t49;

    // 0x180e9daa9: xor rsi, r11
    rsi = t50;

    // 0x180e9daac: or rsi, rax
    rsi = t51;

    // 0x180e9dab9: xor rdx, rax
    rdx = t52;

    // 0x180e9dabc: imul rdx, rax
    rdx = t53;

    // 0x180e9dac0: mov rcx, rdx
    rcx = v4932;

    // 0x180e9dac3: shr rcx, 0x3c
    rcx = t54;

    // 0x180e9dac7: mov r10, rdx
    r10 = v4932;

    // 0x180e9daca: shr r10, 0x20
    r10 = t55;

    // 0x180e9dace: shr r10, cl
    r10 = t56;

    // 0x180e9dad1: xor r10, rdx
    r10 = t57;

    // 0x180e9dad4: imul r10, rax
    r10 = t58;

    // 0x180e9dad8: xor r10, rdi
    r10 = t59;

    // 0x180e9dae5: xor rax, r10
    rax = t60;

    // 0x180e9dae8: or rax, rsi
    rax = t61;

    // 0x180e9daeb: not r14b
    r14 = t62;

    // 0x180e9daee: setne al
    rax = t63;

    // 0x180e9daf1: and al, r14b
    rax = t64;

    // 0x180e9daf4: xor r8b, al
    r8 = t65;

    // 0x180e9daf7: and r8b, bl
    r8 = t66;

    // 0x180e9dafa: xor r8b, al
    r8 = t67;

    // 0x180e9dafd: movzx eax, r8b
    rax = t68;

    // 0x180e9db05: imul r13, rax
    r13 = t69;

    // 0x180e9db09: add r13, r15
    r13 = t70;

    // 0x180e9db0c: mov r9, qword ptr [rbp - 0x28]
    r9 = v2855;

    // 0x180e9db10: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4456;

    // 0x180e9db17: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4496;

    // 0x180e9db2b: mov r15, qword ptr [rbp - 0x70]
    r15 = v2805;

    // 0x180e9db40: sub r13, rsi
    r13 = t71;

    // 0x180e9db4a: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2849;

    // 0x180e9db55: mov rax, r9
    rax = v5078;

    // 0x180e9db58: sub rax, r13
    rax = v5133;

    // 0x180e9db5b: mov r10, qword ptr [rbp - 0x60]
    r10 = v3260;

    // 0x180e9db63: add r13, rdx
    r13 = v5108;

    // 0x180e9db66: mov r14, qword ptr [rax + r13]
    r14 = v4396;

    // 0x180e9db74: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3690;

    // 0x180e9db7b: add rcx, rcx
    rcx = v5163;

    // 0x180e9db7e: mov rax, rsi
    rax = v5161;

    // 0x180e9db81: sub rax, rcx
    rax = v5178;

    // 0x180e9db8e: lea r8, [rsi + rdx]
    r8 = v5188;

    // 0x180e9db92: mov rsi, r8
    rsi = v5190;

    // 0x180e9db95: sub r8, rcx
    r8 = v5190;

    // 0x180e9db98: mov rdi, r8
    rdi = v5194;

    // 0x180e9db9b: mov r12, r8
    r12 = v5194;

    // 0x180e9db9e: or rdi, r14
    rdi = v5202;

    // 0x180e9dba1: add rax, rdx
    rax = v5188;

    // 0x180e9dba4: add rax, r14
    rax = v5213;

    // 0x180e9dba7: mov rcx, rax
    rcx = v5221;

    // 0x180e9dbb5: mov r13, rbx
    r13 = v5127;

    // 0x180e9dbb8: mov rdi, r14
    rdi = v5157;

    // 0x180e9dbce: mov r8, r14
    r8 = v5157;

    // 0x180e9dbd5: mov r9, qword ptr [rbp - 0x20]
    r9 = v4267;

    // 0x180e9dbf6: mov r12, qword ptr [rbp - 0x78]
    r12 = v4236;

    // 0x180e9dc2d: or r12, rax
    r12 = v5414;

    // 0x180e9dc41: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x180e9dc66: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3558;

    // 0x180e9dc7a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4047;

    // 0x180e9dc7e: imul rdx, rsi
    rdx = v5512;

    // 0x180e9dc82: imul rax, qword ptr [rbp - 0x80]
    rax = t72;

    // 0x180e9dc87: add rax, rsi
    rax = t73;

    // 0x180e9dc8a: sub rax, rdx
    rax = t74;

    // 0x180e9dc8d: mov rbx, r13
    rbx = v5254;

    // 0x180e9dc94: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2855;

    // 0x180e9dc9e: sub rsi, rax
    rsi = v5562;

    // 0x180e9dcaa: add rdi, rax
    rdi = v5594;

    // 0x180e9dcb1: add rdi, rsi
    rdi = v5602;

    // 0x180e9dcc5: mov r13, qword ptr [rbp - 0x40]
    r13 = v3690;

    // 0x180e9dcc9: mov rdx, r13
    rdx = v5635;

    // 0x180e9dccf: add rdx, rdx
    rdx = v5639;

    // 0x180e9dcd2: lea rax, [rcx + r13]
    rax = v5633;

    // 0x180e9dcd6: mov rsi, rax
    rsi = v5654;

    // 0x180e9dcd9: sub rax, rdx
    rax = v5654;

    // 0x180e9dce2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4267;

    // 0x180e9dcf9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4236;

    // 0x180e9dd0f: mov rdi, rcx
    rdi = v5754;

    // 0x180e9dd1e: add rax, rax
    rax = v5776;

    // 0x180e9dd2b: lea r12, [r14 + r9]
    r12 = v5791;

    // 0x180e9dd2f: mov rcx, r12
    rcx = v5793;

    // 0x180e9dd32: sub r12, rax
    r12 = v5793;

    // 0x180e9dd42: mov r8, r14
    r8 = v5157;

    // 0x180e9dd4d: mov rax, r14
    rax = v5157;

    // 0x180e9dd7d: mov r10, rdi
    r10 = v5761;

    // 0x180e9dd8e: mov rdi, r13
    rdi = v5635;

    // 0x180e9dd91: xor rdi, rdx
    rdi = v5940;

    // 0x180e9dd98: mov rcx, rdi
    rcx = v5951;

    // 0x180e9dd9f: mov rsi, rdi
    rsi = v5951;

    // 0x180e9ddbd: mov rdi, r13
    rdi = v5635;

    // 0x180e9ddc0: xor rdi, rax
    rdi = v5999;

    // 0x180e9ddc7: mov rcx, rdi
    rcx = v6010;

    // 0x180e9ddce: mov rdx, rdi
    rdx = v6010;

    // 0x180e9ddf9: mov r8, r13
    r8 = v5635;

    // 0x180e9ddfc: xor r8, rdi
    r8 = v6067;

    // 0x180e9de03: mov rcx, r8
    rcx = v6078;

    // 0x180e9de0a: mov rsi, r8
    rsi = v6078;

    // 0x180e9de28: mov r8, r13
    r8 = v5635;

    // 0x180e9de2b: xor r8, rdi
    r8 = v6125;

    // 0x180e9de32: mov rcx, r8
    rcx = v6136;

    // 0x180e9de39: mov r9, r8
    r9 = v6136;

    // 0x180e9de6b: mov r14, rbx
    r14 = v5546;

    // 0x180e9de6e: add r12, r10
    r12 = v5927;

    // 0x180e9de84: mov r8, r13
    r8 = v5635;

    // 0x180e9de87: xor r8, rdi
    r8 = v6231;

    // 0x180e9de8e: mov rcx, r8
    rcx = v6242;

    // 0x180e9de95: mov r9, r8
    r9 = v6242;

    // 0x180e9dec0: mov r8, rcx
    r8 = v6303;

    // 0x180e9ded1: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3729;

    // 0x180e9ded8: xor rsi, rdx
    rsi = v6323;

    // 0x180e9dedf: mov rcx, rsi
    rcx = v6334;

    // 0x180e9dee6: mov rdi, rsi
    rdi = v6334;

    // 0x180e9df06: mov rcx, rdi
    rcx = v6374;

    // 0x180e9df09: sub rcx, rax
    rcx = v6396;

    // 0x180e9df19: imul rdx, qword ptr [rbp - 0x50]
    rdx = v6408;

    // 0x180e9df1e: mov r10, rdx
    r10 = v6416;

    // 0x180e9df2b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4513;

    // 0x180e9df32: mov rdi, r8
    rdi = v6424;

    // 0x180e9df35: xor rdi, rdx
    rdi = t75;

    // 0x180e9df38: imul rdi, rdx
    rdi = t76;

    // 0x180e9df3c: mov rcx, rdi
    rcx = v6435;

    // 0x180e9df3f: shr rcx, 0x3c
    rcx = t77;

    // 0x180e9df43: mov rsi, rdi
    rsi = v6435;

    // 0x180e9df46: shr rsi, 0x20
    rsi = t78;

    // 0x180e9df4a: shr rsi, cl
    rsi = t79;

    // 0x180e9df4d: add r10, rax
    r10 = v6420;

    // 0x180e9df50: xor rsi, rdi
    rsi = t80;

    // 0x180e9df53: imul rsi, rdx
    rsi = t81;

    // 0x180e9df61: mov rdi, r8
    rdi = v6424;

    // 0x180e9df64: mov r9, r8
    r9 = v6424;

    // 0x180e9df67: xor rdi, rdx
    rdi = t82;

    // 0x180e9df6a: imul rdi, rdx
    rdi = t83;

    // 0x180e9df6e: mov rcx, rdi
    rcx = v6496;

    // 0x180e9df71: shr rcx, 0x3c
    rcx = t84;

    // 0x180e9df75: mov rax, rdi
    rax = v6496;

    // 0x180e9df78: shr rax, 0x20
    rax = t85;

    // 0x180e9df7c: shr rax, cl
    rax = t86;

    // 0x180e9df7f: xor rax, rdi
    rax = t87;

    // 0x180e9df82: imul rax, rdx
    rax = t88;

    // 0x180e9df86: xor rsi, rax
    rsi = t89;

    // 0x180e9df93: xor rdx, rsi
    rdx = t90;

    // 0x180e9dfa0: xor r8, rdi
    r8 = t91;

    // 0x180e9dfa3: imul r8, rdi
    r8 = t92;

    // 0x180e9dfa7: mov rcx, r8
    rcx = v6561;

    // 0x180e9dfaa: shr rcx, 0x3c
    rcx = t93;

    // 0x180e9dfae: mov rsi, r8
    rsi = v6561;

    // 0x180e9dfb1: shr rsi, 0x20
    rsi = t94;

    // 0x180e9dfb5: shr rsi, cl
    rsi = t95;

    // 0x180e9dfb8: xor rsi, r8
    rsi = t96;

    // 0x180e9dfbb: imul rsi, rdi
    rsi = t97;

    // 0x180e9dfbf: xor rsi, rax
    rsi = t98;

    // 0x180e9dfcc: mov r8, r9
    r8 = v6487;

    // 0x180e9dfcf: mov r11, r9
    r11 = v6487;

    // 0x180e9dfd2: xor r8, rdi
    r8 = t99;

    // 0x180e9dfd5: imul r8, rdi
    r8 = t100;

    // 0x180e9dfd9: mov rcx, r8
    rcx = v6621;

    // 0x180e9dfdc: shr rcx, 0x3c
    rcx = t101;

    // 0x180e9dfe0: mov r9, r8
    r9 = v6621;

    // 0x180e9dfe3: shr r9, 0x20
    r9 = t102;

    // 0x180e9dfe7: shr r9, cl
    r9 = t103;

    // 0x180e9dff4: xor rcx, rsi
    rcx = t104;

    // 0x180e9dff7: or rcx, rdx
    rcx = t105;

    // 0x180e9dffa: xor r9, r8
    r9 = t106;

    // 0x180e9dffd: imul r9, rdi
    r9 = t107;

    // 0x180e9e001: xor r9, rax
    r9 = t108;

    // 0x180e9e00e: xor rdx, r9
    rdx = t109;

    // 0x180e9e011: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2807;

    // 0x180e9e01f: mov rsi, r14
    rsi = v6205;

    // 0x180e9e03c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5029;

    // 0x180e9e040: and dil, sil
    rdi = t110;

    // 0x180e9e043: mov r8, r14
    r8 = v6205;

    // 0x180e9e046: lea r9, [r10 + r15]
    r9 = v6464;

    // 0x180e9e04a: mov rbx, r10
    rbx = v6464;

    // 0x180e9e06f: or rdx, rcx
    rdx = t111;

    // 0x180e9e072: sete sil
    rsi = t112;

    // 0x180e9e07a: mov rdx, r11
    rdx = v6612;

    // 0x180e9e087: xor rdx, r10
    rdx = t113;

    // 0x180e9e08a: imul rdx, r10
    rdx = t114;

    // 0x180e9e08e: mov rcx, rdx
    rcx = v6828;

    // 0x180e9e091: shr rcx, 0x3c
    rcx = t115;

    // 0x180e9e095: mov rdi, rdx
    rdi = v6828;

    // 0x180e9e098: shr rdi, 0x20
    rdi = t116;

    // 0x180e9e09c: shr rdi, cl
    rdi = t117;

    // 0x180e9e09f: xor rdi, rdx
    rdi = t118;

    // 0x180e9e0a2: imul rdi, r10
    rdi = t119;

    // 0x180e9e0a6: xor rdi, rax
    rdi = t120;

    // 0x180e9e0b0: mov rax, rdi
    rax = v6868;

    // 0x180e9e0b3: sub rax, rbx
    rax = t121;

    // 0x180e9e0b6: sub rax, r15
    rax = v6888;

    // 0x180e9e0b9: sub rax, r14
    rax = v6896;

    // 0x180e9e0c6: add r10, rax
    r10 = t122;

    // 0x180e9e0df: add rax, r9
    rax = v6755;

    // 0x180e9e0f9: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3027;

    // 0x180e9e100: mov rsi, rbx
    rsi = v6977;

    // 0x180e9e103: xor rsi, r13
    rsi = t123;

    // 0x180e9e106: imul rsi, r13
    rsi = t124;

    // 0x180e9e10a: mov rcx, rsi
    rcx = v6988;

    // 0x180e9e10d: shr rcx, 0x3c
    rcx = t125;

    // 0x180e9e111: mov rdi, rsi
    rdi = v6988;

    // 0x180e9e114: shr rdi, 0x20
    rdi = t126;

    // 0x180e9e118: shr rdi, cl
    rdi = t127;

    // 0x180e9e125: mov rdx, rbx
    rdx = v6977;

    // 0x180e9e128: xor rdx, r8
    rdx = t128;

    // 0x180e9e12b: imul rdx, r8
    rdx = t129;

    // 0x180e9e12f: mov rcx, rdx
    rcx = v7028;

    // 0x180e9e132: shr rcx, 0x3c
    rcx = t130;

    // 0x180e9e136: mov rax, rdx
    rax = v7028;

    // 0x180e9e139: shr rax, 0x20
    rax = t131;

    // 0x180e9e13d: shr rax, cl
    rax = t132;

    // 0x180e9e140: xor rdi, rsi
    rdi = t133;

    // 0x180e9e143: imul rdi, r13
    rdi = t134;

    // 0x180e9e147: xor rax, rdx
    rax = t135;

    // 0x180e9e14a: imul rax, r8
    rax = t136;

    // 0x180e9e14e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2807;

    // 0x180e9e163: xor rax, rdi
    rax = t137;

    // 0x180e9e181: mov rdx, rbx
    rdx = v6977;

    // 0x180e9e184: xor rdx, rax
    rdx = t138;

    // 0x180e9e187: imul rdx, rax
    rdx = t139;

    // 0x180e9e18b: mov rcx, rdx
    rcx = v7137;

    // 0x180e9e18e: shr rcx, 0x3c
    rcx = t140;

    // 0x180e9e192: mov rsi, rdx
    rsi = v7137;

    // 0x180e9e195: shr rsi, 0x20
    rsi = t141;

    // 0x180e9e199: shr rsi, cl
    rsi = t142;

    // 0x180e9e19c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5108;

    // 0x180e9e1a0: mov r8, qword ptr [rbp - 0x68]
    r8 = v5239;

    // 0x180e9e1a4: mov r13, qword ptr [rbp - 0x98]
    r13 = v5444;

    // 0x180e9e1af: xor rsi, rdx
    rsi = t143;

    // 0x180e9e1b2: imul rsi, rax
    rsi = t144;

    // 0x180e9e1b6: xor rsi, rdi
    rsi = t145;

    // 0x180e9e1c6: sete r8b
    r8 = t146;

    // 0x180e9e1db: mov rdx, rbx
    rdx = v6977;

    // 0x180e9e1de: xor rdx, rax
    rdx = t147;

    // 0x180e9e1e1: imul rdx, rax
    rdx = t148;

    // 0x180e9e1e5: mov rcx, rdx
    rcx = v7228;

    // 0x180e9e1e8: shr rcx, 0x3c
    rcx = t149;

    // 0x180e9e1ec: mov rsi, rdx
    rsi = v7228;

    // 0x180e9e1ef: shr rsi, 0x20
    rsi = t150;

    // 0x180e9e1f3: shr rsi, cl
    rsi = t151;

    // 0x180e9e200: mov r13, qword ptr [rbp - 0x90]
    r13 = v5614;

    // 0x180e9e20b: xor rsi, rdx
    rsi = t152;

    // 0x180e9e20e: imul rsi, rax
    rsi = t153;

    // 0x180e9e212: xor rsi, rdi
    rsi = t154;

    // 0x180e9e222: sete r12b
    r12 = t155;

    // 0x180e9e237: xor rbx, rax
    rbx = t156;

    // 0x180e9e23a: imul rbx, rax
    rbx = t157;

    // 0x180e9e23e: mov rcx, rbx
    rcx = v7315;

    // 0x180e9e241: shr rcx, 0x3c
    rcx = t158;

    // 0x180e9e245: mov rsi, rbx
    rsi = v7315;

    // 0x180e9e248: shr rsi, 0x20
    rsi = t159;

    // 0x180e9e24c: shr rsi, cl
    rsi = t160;

    // 0x180e9e24f: xor rsi, rbx
    rsi = t161;

    // 0x180e9e252: imul rsi, rax
    rsi = t162;

    // 0x180e9e256: xor rsi, rdi
    rsi = t163;

    // 0x180e9e259: sub rsi, qword ptr [rbp - 0xf0]
    rsi = t164;

    // 0x180e9e260: sub rsi, r15
    rsi = v7362;

    // 0x180e9e263: sub rsi, r14
    rsi = v7370;

    // 0x180e9e266: sub rsi, r10
    rsi = v7378;

    // 0x180e9e269: sub rsi, r11
    rsi = v7386;

    // 0x180e9e276: add rax, rsi
    rax = t165;

    // 0x180e9e280: add r9, qword ptr [rbp - 0xe8]
    r9 = v7412;

    // 0x180e9e287: add r9, r11
    r9 = v7420;

    // 0x180e9e297: and r8b, byte ptr [rbp - 1]
    r8 = t166;

    // 0x180e9e29b: and r8b, r12b
    r8 = t167;

    // 0x180e9e29e: movzx ecx, r8b
    rcx = t168;

    // 0x180e9e2a9: add rdx, rax
    rdx = v7438;

    // 0x180e9e2b0: or rcx, qword ptr [rbp - 0xe0]
    rcx = v7088;

    // 0x180e9e2b7: mov rdi, rcx
    rdi = v7494;

    // 0x180e9e2c8: imul rax, qword ptr [rbp - 0xc0]
    rax = t169;

    // 0x180e9e2d3: mov bl, byte ptr [rbp - 3]
    rbx = t170;

    // 0x180e9e2d6: or bl, dl
    rbx = t171;

    // 0x180e9e2d8: mov sil, byte ptr [rbp - 2]
    rsi = t172;

    // 0x180e9e2dc: or sil, dl
    rsi = t173;

    // 0x180e9e2df: and sil, bl
    rsi = t174;

    // 0x180e9e2e2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5029;

    // 0x180e9e2e6: not cl
    rcx = t175;

    // 0x180e9e2e8: or cl, dl
    rcx = t176;

    // 0x180e9e2ea: and cl, sil
    rcx = t177;

    // 0x180e9e2ed: movzx ecx, cl
    rcx = t178;

    // 0x180e9e2f0: or rcx, rdi
    rcx = v7567;

    // 0x180e9e2f3: imul rax, rcx
    rax = t179;

    // 0x180e9e2f7: add rax, qword ptr [rbp - 0xa8]
    rax = t180;

    // 0x180e9e2fe: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5157;

    // 0x180e9e30a: add rcx, rcx
    rcx = v7592;

    // 0x180e9e317: lea rdi, [rdx + r14]
    rdi = v7607;

    // 0x180e9e31b: mov r11, rdi
    r11 = v7609;

    // 0x180e9e31e: sub rdi, rcx
    rdi = v7609;

    // 0x180e9e33a: mov r15, qword ptr [rbp - 0x130]
    r15 = v3220;

    // 0x180e9e341: lea rcx, [r15 + rsi]
    rcx = t181;

    // 0x180e9e34a: mov r12, qword ptr [rbp - 0x138]
    r12 = v3205;

    // 0x180e9e351: mov r9, r12
    r9 = v7637;

    // 0x180e9e354: sub r9, rcx
    r9 = v7639;

    // 0x180e9e357: mov r8, qword ptr [rbp - 0x40]
    r8 = v3690;

    // 0x180e9e35b: add r8, rsi
    r8 = v7627;

    // 0x180e9e361: mov r13, qword ptr [rbp - 0x50]
    r13 = v4047;

    // 0x180e9e365: imul r8, r13
    r8 = v7659;

    // 0x180e9e36c: add r15, rsi
    r15 = t182;

    // 0x180e9e36f: sub r15, rcx
    r15 = v7681;

    // 0x180e9e387: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5836;

    // 0x180e9e394: mov r14, qword ptr [rbp - 0x10]
    r14 = v5816;

    // 0x180e9e3d2: add rdi, r9
    rdi = v7784;

    // 0x180e9e3d5: add r10, r9
    r10 = v7790;

    // 0x180e9e3d8: mov r9, r12
    r9 = v7637;

    // 0x180e9e3e5: sub r9, rcx
    r9 = v7828;

    // 0x180e9e3e8: add rcx, rdx
    rcx = v7623;

    // 0x180e9e3ee: sub rdi, r15
    rdi = v7802;

    // 0x180e9e3f1: sub r10, r15
    r10 = v7810;

    // 0x180e9e3f4: sub r9, r15
    r9 = v7836;

    // 0x180e9e3f7: add rcx, r15
    rcx = v7852;

    // 0x180e9e3fa: mov r11, qword ptr [rbp - 0x20]
    r11 = v6780;

    // 0x180e9e402: sub r10, rdi
    r10 = v7868;

    // 0x180e9e405: sub r9, rdi
    r9 = v7876;

    // 0x180e9e408: add rcx, rdi
    rcx = v7884;

    // 0x180e9e40b: mov r8, qword ptr [rbp - 0x38]
    r8 = v6922;

    // 0x180e9e413: sub r9, r10
    r9 = v7906;

    // 0x180e9e416: add rcx, r10
    rcx = v7914;

    // 0x180e9e426: mov r10, qword ptr [rbp - 0x18]
    r10 = v7494;

    // 0x180e9e42e: add rsi, r9
    rsi = v7956;

    // 0x180e9e431: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3595;

    // 0x180e9e438: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3027;

    // 0x180e9e43f: sub rbx, rdi
    rbx = v7970;

    // 0x180e9e444: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4025;

    // 0x180e9e44b: or rcx, qword ptr [rbp - 0x120]
    rcx = v3945;

    // 0x180e9e452: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x180e9e459: mov r9, qword ptr [rbp - 0x68]
    r9 = v7475;

    // 0x180e9e46b: mov rsi, rcx
    rsi = v7996;

    // 0x180e9e471: mov rax, qword ptr [rbp - 0x28]
    rax = v6303;

    // 0x180e9e477: mov rcx, r10
    rcx = v7954;

    // 0x180e9e47a: or rcx, r8
    rcx = v7922;

    // 0x180e9e481: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6712;

    // 0x180e9e488: or rcx, r15
    rcx = v8066;

    // 0x180e9e48b: or rcx, r11
    rcx = v7892;

    // 0x180e9e48e: or rcx, rdx
    rcx = v8039;

    // 0x180e9e495: add rcx, rdi
    rcx = v7968;

    // 0x180e9e4a9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2805;

    // 0x180e9e4c9: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3040;

    // 0x180e9e4e4: mov rsi, rax
    rsi = v8037;

    // 0x180e9e4eb: sub r10, rsi
    r10 = v8122;

    // 0x180e9e4f4: imul r9, r13
    r9 = v8174;

    // 0x180e9e4f8: sub rcx, rsi
    rcx = v8144;

    // 0x180e9e4fe: mov rax, qword ptr [rbp - 0x48]
    rax = v5157;

    // 0x180e9e50c: add r11, r11
    r11 = v8206;

    // 0x180e9e519: lea rbx, [rax + r8]
    rbx = v8221;

    // 0x180e9e524: mov r14, rbx
    r14 = v8225;

    // 0x180e9e527: sub rbx, r11
    rbx = v8225;

    // 0x180e9e52a: mov r11, rcx
    r11 = v8194;

    // 0x180e9e531: mov r13, r15
    r13 = v8066;

    // 0x180e9e53b: mov r12, r8
    r12 = v8251;

    // 0x180e9e54b: mov rax, qword ptr [rbp - 0x58]
    rax = v5836;

    // 0x180e9e55c: mov r12, qword ptr [rbp - 0x10]
    r12 = v5816;

    // 0x180e9e59d: add rsi, rdi
    rsi = v8116;

    // 0x180e9e5a0: sub rbx, r11
    rbx = v8356;

    // 0x180e9e5a6: sub r14, r11
    r14 = v8364;

    // 0x180e9e5af: sub rcx, r11
    rcx = v8194;

    // 0x180e9e5b2: add rsi, r11
    rsi = v8412;

    // 0x180e9e5ba: sub r14, rbx
    r14 = v8404;

    // 0x180e9e5bd: sub rcx, rbx
    rcx = v8420;

    // 0x180e9e5c0: add rsi, rbx
    rsi = v8428;

    // 0x180e9e5c8: sub rcx, r14
    rcx = v8448;

    // 0x180e9e5cb: add rsi, r14
    rsi = v8456;

    // 0x180e9e5db: mov rax, qword ptr [rbp - 0x18]
    rax = v7494;

    // 0x180e9e5e3: add rdi, rcx
    rdi = v8486;

    // 0x180e9e5e6: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5364;

    // 0x180e9e5f8: mov r14, qword ptr [rbp - 0x30]
    r14 = v2807;

    // 0x180e9e608: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x180e9e632: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5157;

    // 0x180e9e63e: add rcx, rcx
    rcx = v8580;

    // 0x180e9e647: add r9, rsi
    r9 = v8595;

    // 0x180e9e64a: mov r11, r9
    r11 = v8597;

    // 0x180e9e64d: sub r9, rcx
    r9 = v8597;

    // 0x180e9e656: mov r12, qword ptr [rbp - 0x160]
    r12 = v3053;

    // 0x180e9e65d: add r12, r10
    r12 = t183;

    // 0x180e9e660: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4047;

    // 0x180e9e664: or rsi, qword ptr [rbp - 0x28]
    rsi = v8639;

    // 0x180e9e668: mov rbx, rsi
    rbx = v8641;

    // 0x180e9e66b: or rbx, r13
    rbx = v8648;

    // 0x180e9e66e: imul rbx, r12
    rbx = v8631;

    // 0x180e9e67b: mov r8, qword ptr [rbp - 0x58]
    r8 = v5836;

    // 0x180e9e686: mov r14, r11
    r14 = v8615;

    // 0x180e9e6a1: mov r8, qword ptr [rbp - 0x10]
    r8 = v5816;

    // 0x180e9e6b7: mov r14, r11
    r14 = v8757;

    // 0x180e9e6e0: sub r10, rbx
    r10 = t184;

    // 0x180e9e6e3: add rcx, r10
    rcx = t185;

    // 0x180e9e6e6: add r15, r10
    r15 = t186;

    // 0x180e9e6e9: mov r8, qword ptr [rbp - 0x20]
    r8 = v6780;

    // 0x180e9e6f1: add rbx, rcx
    rbx = v8657;

    // 0x180e9e6f4: sub r15, rcx
    r15 = v8810;

    // 0x180e9e6f7: add rdi, rbx
    rdi = t187;

    // 0x180e9e6fa: mov rcx, r12
    rcx = v8631;

    // 0x180e9e6fd: sub rcx, rbx
    rcx = t188;

    // 0x180e9e700: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6922;

    // 0x180e9e708: add rdi, r15
    rdi = v8840;

    // 0x180e9e70b: sub rcx, r15
    rcx = v8850;

    // 0x180e9e712: add rcx, rdi
    rcx = v8864;

    // 0x180e9e715: mov r14, qword ptr [rbp - 0x88]
    r14 = v2673;

    // 0x180e9e72d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8738;

    // 0x180e9e75e: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3066;

    // 0x180e9e765: mov r10, qword ptr [rbp - 0x158]
    r10 = v3534;

    // 0x180e9e76c: sub rdi, r10
    rdi = v8958;

    // 0x180e9e76f: or rdx, r13
    rdx = v8249;

    // 0x180e9e776: add r10, rdx
    r10 = v8977;

    // 0x180e9e779: sub rcx, r10
    rcx = v8948;

    // 0x180e9e780: sub r9, r10
    r9 = v8954;

    // 0x180e9e783: add r10, rcx
    r10 = v8997;

    // 0x180e9e786: sub r9, rcx
    r9 = v9001;

    // 0x180e9e789: add rcx, rdx
    rcx = v8977;

    // 0x180e9e78c: sub rdi, rcx
    rdi = v8962;

    // 0x180e9e793: mov r15, rbx
    r15 = v8858;

    // 0x180e9e796: add r10, r9
    r10 = v9041;

    // 0x180e9e799: mov rcx, rdi
    rcx = v9033;

    // 0x180e9e79c: sub rcx, r9
    rcx = v9055;

    // 0x180e9e7a3: mov rbx, rax
    rbx = v8494;

    // 0x180e9e7a6: add rcx, r10
    rcx = v9047;

    // 0x180e9e7ba: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5761;

    // 0x180e9e7d0: mov r10, qword ptr [rbp - 0x170]
    r10 = v3079;

    // 0x180e9e7d7: add r10, r9
    r10 = v9100;

    // 0x180e9e7da: imul rsi, r10
    rsi = v9106;

    // 0x180e9e7e1: mov r11, qword ptr [rbp - 0x148]
    r11 = v4365;

    // 0x180e9e7e8: add r11, r9
    r11 = v9126;

    // 0x180e9e7f5: mov rax, qword ptr [rbp - 0x48]
    rax = v5157;

    // 0x180e9e801: add rdx, r9
    rdx = v9118;

    // 0x180e9e80b: sub r10, r11
    r10 = v9158;

    // 0x180e9e811: sub rdi, r11
    rdi = v9144;

    // 0x180e9e814: sub rdx, r11
    rdx = v9146;

    // 0x180e9e817: add rsi, r11
    rsi = v9154;

    // 0x180e9e81e: sub rdx, rdi
    rdx = v9190;

    // 0x180e9e821: mov rcx, r10
    rcx = v9166;

    // 0x180e9e824: sub rcx, rdi
    rcx = v9218;

    // 0x180e9e827: add rsi, rdi
    rsi = v9206;

    // 0x180e9e82e: sub rcx, rdx
    rcx = v9220;

    // 0x180e9e831: add rsi, rdx
    rsi = v9236;

    // 0x180e9e838: add rsi, rcx
    rsi = v9256;

    // 0x180e9e842: mov rcx, r13
    rcx = v8249;

    // 0x180e9e845: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3092;

    // 0x180e9e85e: add rdx, rdi
    rdx = v9281;

    // 0x180e9e86b: imul rsi, rdi
    rsi = t189;

    // 0x180e9e87d: add rsi, rdi
    rsi = v9303;

    // 0x180e9e884: add rdx, rsi
    rdx = v9293;

    // 0x180e9e887: sub rdi, rsi
    rdi = v9309;

    // 0x180e9e88f: add rdi, rdx
    rdi = v9325;

    // 0x180e9e892: mov rcx, qword ptr [rbp - 0x188]
    rcx = v2905;

    // 0x180e9e899: mov r9, rcx
    r9 = v9353;

    // 0x180e9e8b2: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3118;

    // 0x180e9e8bc: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3105;

    // 0x180e9e8e0: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3729;

    // 0x180e9e8e7: mov rdx, r11
    rdx = v9417;

    // 0x180e9e8ea: xor rdx, rax
    rdx = v9415;

    // 0x180e9e8f1: mov rcx, rdx
    rcx = v9428;

    // 0x180e9e8f8: mov r10, rdx
    r10 = v9428;

    // 0x180e9e913: mov rdx, r11
    rdx = v9417;

    // 0x180e9e916: xor rdx, rax
    rdx = v9468;

    // 0x180e9e91d: mov rcx, rdx
    rcx = v9479;

    // 0x180e9e920: mov r11, rdx
    r11 = v9479;

    // 0x180e9e970: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6303;

    // 0x180e9e974: mov rcx, rdx
    rcx = v9566;

    // 0x180e9e97b: mov r10, rdx
    r10 = v9566;

    // 0x180e9e97e: mov r8, rdx
    r8 = v9566;

    // 0x180e9e985: sub r9, r10
    r9 = v9357;

    // 0x180e9e988: mov rdx, r14
    rdx = v9369;

    // 0x180e9e98b: sbb rdx, rcx
    rdx = v9590;

    // 0x180e9e9ae: mov r15, qword ptr [rbp - 0x50]
    r15 = v4047;

    // 0x180e9e9ba: sub rsi, r10
    rsi = v9399;

    // 0x180e9e9bd: sbb rbx, rcx
    rbx = v9407;

    // 0x180e9e9c0: sub rsi, r11
    rsi = v9646;

    // 0x180e9e9c3: sbb rbx, r9
    rbx = v9654;

    // 0x180e9e9c6: mov r12, qword ptr [rbp - 0x80]
    r12 = v5029;

    // 0x180e9e9ca: mov rax, qword ptr [rbp - 0xb0]
    rax = v2849;

    // 0x180e9e9d4: mov r14, qword ptr [rbp - 0x60]
    r14 = v3260;

    // 0x180e9e9e1: mov dl, byte ptr [rbp - 0x90]
    rdx = t190;

    // 0x180e9e9e7: and dl, byte ptr [rbp - 1]
    rdx = t191;

    // 0x180e9e9ea: and dl, byte ptr [rbp - 0x98]
    rdx = t192;

    // 0x180e9e9f0: movzx edx, dl
    rdx = t193;

    // 0x180e9e9f8: mov r14, qword ptr [rbp - 0x38]
    r14 = v6922;

    // 0x180e9e9ff: mov rax, r12
    rax = v9682;

    // 0x180e9ea08: mov rdx, rax
    rdx = v9752;

    // 0x180e9ea0b: mov rax, rsi
    rax = v9662;

    // 0x180e9ea11: add rdx, rbx
    rdx = v9759;

    // 0x180e9ea14: add r10, qword ptr [rbp - 0x190]
    r10 = v2925;

    // 0x180e9ea22: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x180e9ea31: add r10, r11
    r10 = v9642;

    // 0x180e9ea37: add r10, rax
    r10 = v9767;

    // 0x180e9ea5e: imul rax, r15
    rax = v9865;

    // 0x180e9ea73: add rcx, rax
    rcx = v9873;

    // 0x180e9ea83: mov r9, qword ptr [rbp - 0x20]
    r9 = v6780;

    // 0x180e9ea8b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6868;

    // 0x180e9ea92: sub rdx, rcx
    rdx = t194;

    // 0x180e9ea95: sub rdx, rax
    rdx = v9917;

    // 0x180e9ea98: mov rsi, rdx
    rsi = v9925;

    // 0x180e9eaa5: add rdx, rsi
    rdx = t195;

    // 0x180e9eaaf: add rcx, rax
    rcx = v9945;

    // 0x180e9eac3: add rax, rdx
    rax = v9963;

    // 0x180e9eadc: add rcx, qword ptr [rbp - 0x1a0]
    rcx = v3001;

    // 0x180e9eafb: add rax, rdx
    rax = v10014;

    // 0x180e9eafe: imul rax, r15
    rax = v10016;

    // 0x180e9eb16: sub rdx, rsi
    rdx = v10028;

    // 0x180e9eb2a: sub rdx, rdi
    rdx = v10050;

    // 0x180e9eb3e: sub rdx, r9
    rdx = v10072;

    // 0x180e9eb56: add rax, rsi
    rax = v10116;

    // 0x180e9eb59: add rax, rdi
    rax = v10124;

    // 0x180e9eb5c: add rax, r9
    rax = v10132;

    // 0x180e9eb5f: add rax, r10
    rax = v10140;

    // 0x180e9eb7a: pop rbp
    rbp = v2057;

    // 0x1804bf216: mov rbp, rsp
    rbp = v10187;

    // 0x1804bf220: mov rax, qword ptr [r12]
    rax = v7998;

    // 0x1804bf22b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1804bf233: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1804bf242: mov r10, qword ptr [r12 + 0x198]
    r10 = v9975;

    // 0x1804bf2a6: mov r9, rdx
    r9 = v10337;

    // 0x1804bf2ba: lea rcx, [rdx + r8]
    rcx = t196;

    // 0x1804bf2be: mov rsi, rdx
    rsi = v10354;

    // 0x1804bf2c8: sub rcx, rdi
    rcx = t197;

    // 0x1804bf2cb: sub rcx, rax
    rcx = v10377;

    // 0x1804bf2e9: add rax, rdx
    rax = v10407;

    // 0x1804bf2ec: add rsi, qword ptr [r12 + 0x120]
    rsi = t198;

    // 0x1804bf2fb: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1804bf307: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1804bf313: mov rdx, qword ptr [r12 + 0x78]
    rdx = v7580;

    // 0x1804bf31f: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1804bf32e: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v7960;

    // 0x1804bf33d: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x1804bf34c: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v8500;

    // 0x1804bf35b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v9260;

    // 0x1804bf36a: mov rdx, qword ptr [r12 + 0x178]
    rdx = v9345;

    // 0x1804bf379: mov rdx, qword ptr [r12 + 0x188]
    rdx = v9833;

    // 0x1804bf388: mov rdx, qword ptr [r12 + 0x180]
    rdx = v9825;

    // 0x1804bf3b6: mov rax, rcx
    rax = v10609;

    // 0x1804bf3d3: mov rdx, r15
    rdx = v10596;

    // 0x1804bf3d6: xor rdx, rax
    rdx = v10648;

    // 0x1804bf3dd: mov rcx, rdx
    rcx = v10659;

    // 0x1804bf3e4: mov r8, rdx
    r8 = v10659;

    // 0x1804bf3f1: mov rbx, r8
    rbx = v10688;

    // 0x1804bf3fe: mov r8, r15
    r8 = v10596;

    // 0x1804bf401: xor r8, rdx
    r8 = v10697;

    // 0x1804bf408: mov rcx, r8
    rcx = v10708;

    // 0x1804bf40f: mov r9, r8
    r9 = v10708;

    // 0x1804bf44a: mov r8, r15
    r8 = v10596;

    // 0x1804bf44d: xor r8, rax
    r8 = v10788;

    // 0x1804bf454: mov rcx, r8
    rcx = v10799;

    // 0x1804bf45b: mov r9, r8
    r9 = v10799;

    // 0x1804bf48e: or rcx, rdx
    rcx = v10768;

    // 0x1804bf49e: mov r8, r15
    r8 = v10596;

    // 0x1804bf4a1: xor r8, rdx
    r8 = v10902;

    // 0x1804bf4a8: mov rcx, r8
    rcx = v10913;

    // 0x1804bf4af: mov r9, r8
    r9 = v10913;

    // 0x1804bf4ea: imul rdi, rcx
    rdi = v10640;

    // 0x1804bf526: add r9, r11
    r9 = t199;

    // 0x1804bf529: mov rax, r9
    rax = v11075;

    // 0x1804bf530: sub rax, r14
    rax = t200;

    // 0x1804bf533: sub rax, rsi
    rax = t201;

    // 0x1804bf536: sub rax, rcx
    rax = v11104;

    // 0x1804bf539: sub rax, rdi
    rax = t202;

    // 0x1804bf546: add r8, rax
    r8 = t203;

    // 0x1804bf54f: add rsi, rcx
    rsi = v11146;

    // 0x1804bf557: add rsi, r8
    rsi = v11154;

    // 0x1804bf564: mov rbx, qword ptr [rax + rsi]
    rbx = v5364;

    // 0x1804bf56f: mov rcx, r15
    rcx = v10596;

    // 0x1804bf580: sub rsi, r15
    rsi = v11201;

    // 0x1804bf5ad: mov r13, r15
    r13 = v10596;

    // 0x1804bf5c6: mov r8, rbx
    r8 = v11176;

    // 0x1804bf5f6: mov rdi, r15
    rdi = v10596;

    // 0x1804bf5fd: mov r15, rbx
    r15 = v11176;

    // 0x1804bf661: mov r10, rax
    r10 = v11552;

    // 0x1804bf66b: mov rcx, r10
    rcx = v11570;

    // 0x1804bf672: mov rdx, r10
    rdx = v11570;

    // 0x1804bf689: mov r11, rax
    r11 = v11552;

    // 0x1804bf693: mov rcx, r11
    rcx = v11617;

    // 0x1804bf69a: mov r14, r11
    r14 = v11617;

    // 0x1804bf6d7: mov r10, rax
    r10 = v11552;

    // 0x1804bf6e1: mov rcx, r10
    rcx = v11711;

    // 0x1804bf6e8: mov r11, r10
    r11 = v11711;

    // 0x1804bf728: mov r10, rax
    r10 = v11552;

    // 0x1804bf732: mov rcx, r10
    rcx = v11813;

    // 0x1804bf739: mov r11, r10
    r11 = v11813;

    // 0x1804bf775: mov r11, rcx
    r11 = v11887;

    // 0x1804bf77c: add rsi, qword ptr [rbp - 0x10]
    rsi = v11182;

    // 0x1804bf780: mov r10, qword ptr [rbp - 0x78]
    r10 = v10265;

    // 0x1804bf78f: sub r9, rcx
    r9 = t204;

    // 0x1804bf792: sub r9, rsi
    r9 = v11927;

    // 0x1804bf79f: add rax, r9
    rax = t205;

    // 0x1804bf7a2: add rsi, rcx
    rsi = v11925;

    // 0x1804bf7a5: mov r9, rcx
    r9 = v11925;

    // 0x1804bf7a8: mov r15, qword ptr [rbp - 0x70]
    r15 = v10337;

    // 0x1804bf7be: mov rcx, rbx
    rcx = v11176;

    // 0x1804bf7d9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10557;

    // 0x1804bf7e0: sub rdx, rcx
    rdx = t206;

    // 0x1804bf7e3: add rdx, rbx
    rdx = v12032;

    // 0x1804bf7ea: add rdx, rcx
    rdx = v12030;

    // 0x1804bf7f1: mov rax, qword ptr [rbp - 0xf0]
    rax = v10224;

    // 0x1804bf7f8: mov rcx, rax
    rcx = v12071;

    // 0x1804bf7fb: shr rcx, 0x26
    rcx = t207;

    // 0x1804bf7ff: add rax, 8
    rax = t208;

    // 0x1804bf803: and rax, r14
    rax = t209;

    // 0x1804bf80a: adc ecx, 0
    rcx = t210;

    // 0x1804bf80d: shl rcx, 0x26
    rcx = t211;

    // 0x1804bf811: or rcx, rax
    rcx = t212;

    // 0x1804bf814: mov rbx, rcx
    rbx = v12121;

    // 0x1804bf81b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10269;

    // 0x1804bf81f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10609;

    // 0x1804bf833: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10222;

    // 0x1804bf84e: add rsi, rax
    rsi = v12183;

    // 0x1804bf851: mov rax, rbx
    rax = v12128;

    // 0x1804bf854: sub rax, r9
    rax = t213;

    // 0x1804bf85b: mov rax, qword ptr [rax + r9]
    rax = v12052;

    // 0x1804bf863: sub rax, r9
    rax = t214;

    // 0x1804bf866: sub rax, rsi
    rax = v12223;

    // 0x1804bf869: add rsi, r9
    rsi = v11961;

    // 0x1804bf87e: mov r8, qword ptr [rbp - 0x50]
    r8 = v10596;

    // 0x1804bf897: or rdx, r13
    rdx = v12277;

    // 0x1804bf8b7: or rdx, rax
    rdx = v12339;

    // 0x1804bf8c1: mov rax, r8
    rax = v12273;

    // 0x1804bf8cb: add rax, rdx
    rax = v12355;

    // 0x1804bf8f4: mov rax, r8
    rax = v12273;

    // 0x1804bf8fd: mov rbx, rax
    rbx = v12439;

    // 0x1804bf915: mov rdi, rsi
    rdi = v12483;

    // 0x1804bf91f: mov rax, r8
    rax = v12273;

    // 0x1804bf944: mov rdx, rax
    rdx = v12509;

    // 0x1804bf972: mov r9, qword ptr [rbp - 0x18]
    r9 = v11176;

    // 0x1804bf976: mov rax, r9
    rax = v12630;

    // 0x1804bf987: mov r10, r9
    r10 = v12630;

    // 0x1804bf9d9: mov r14, rbx
    r14 = v12448;

    // 0x1804bfa4d: mov r11, qword ptr [rbp - 0x50]
    r11 = v10596;

    // 0x1804bfa7d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11176;

    // 0x1804bfaf8: mov rax, qword ptr [rbp - 0x48]
    rax = v12773;

    // 0x1804bfb21: mov rax, r8
    rax = v13302;

    // 0x1804bfb2b: mov rcx, rax
    rcx = v13320;

    // 0x1804bfb32: mov rdi, rax
    rdi = v13320;

    // 0x1804bfb49: mov r9, r8
    r9 = v13302;

    // 0x1804bfb53: mov rcx, r9
    rcx = v13367;

    // 0x1804bfb5a: mov rax, r9
    rax = v13367;

    // 0x1804bfb7c: mov rsi, r8
    rsi = v13302;

    // 0x1804bfb86: mov rcx, rsi
    rcx = v13429;

    // 0x1804bfb8d: mov r9, rsi
    r9 = v13429;

    // 0x1804bfbcf: mov rcx, r8
    rcx = v13510;

    // 0x1804bfbd6: mov rdi, r8
    rdi = v13510;

    // 0x1804bfbfd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10222;

    // 0x1804bfc15: mov r12, qword ptr [rbp - 0x118]
    r12 = v10237;

    // 0x1804bfc41: mov r14, qword ptr [rbp - 0x68]
    r14 = v10994;

    // 0x1804bfc45: or rcx, r14
    rcx = v13652;

    // 0x1804bfc48: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12611;

    // 0x1804bfc4c: imul rcx, rdx
    rcx = v13661;

    // 0x1804bfc55: add rax, rdx
    rax = v13661;

    // 0x1804bfc58: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12121;

    // 0x1804bfc5c: sub rsi, r13
    rsi = t215;

    // 0x1804bfc66: sub rsi, rcx
    rsi = t216;

    // 0x1804bfc6e: add rdx, rax
    rdx = v13689;

    // 0x1804bfc78: sub rsi, rax
    rsi = v13699;

    // 0x1804bfc7b: mov r13, qword ptr [rbp - 0x70]
    r13 = v10337;

    // 0x1804bfc87: mov rdx, r11
    rdx = v12986;

    // 0x1804bfc8a: mov rax, r11
    rax = v12986;

    // 0x1804bfca1: mov rcx, r11
    rcx = v12986;

    // 0x1804bfcbc: add rsi, rcx
    rsi = v13811;

    // 0x1804bfcbf: mov rbx, rsi
    rbx = v13819;

    // 0x1804bfccc: xor rdx, rax
    rdx = v13829;

    // 0x1804bfcd3: mov rcx, rdx
    rcx = v13838;

    // 0x1804bfcda: mov rsi, rdx
    rsi = v13838;

    // 0x1804bfd06: mov r11, qword ptr [rbp - 0x18]
    r11 = v11176;

    // 0x1804bfd0a: mov r8, r11
    r8 = v13897;

    // 0x1804bfd14: mov rcx, r8
    rcx = v13908;

    // 0x1804bfd1b: mov rdi, r8
    rdi = v13908;

    // 0x1804bfd2f: mov r10, r11
    r10 = v13897;

    // 0x1804bfd39: mov rcx, r10
    rcx = v13948;

    // 0x1804bfd40: mov rsi, r10
    rsi = v13948;

    // 0x1804bfd63: imul rax, r14
    rax = v13887;

    // 0x1804bfd6a: mov r10, qword ptr [rbp - 0x78]
    r10 = v10265;

    // 0x1804bfda8: mov r8, r11
    r8 = v13897;

    // 0x1804bfdb2: mov rcx, r8
    rcx = v14098;

    // 0x1804bfdb9: mov r9, r8
    r9 = v14098;

    // 0x1804bfdcf: mov r14, r10
    r14 = v14020;

    // 0x1804bfdf4: mov r9, r11
    r9 = v13897;

    // 0x1804bfdfe: mov rcx, r9
    rcx = v14193;

    // 0x1804bfe05: mov r10, r9
    r10 = v14193;

    // 0x1804bfe3b: mov r8, rcx
    r8 = v14270;

    // 0x1804bfe53: mov rcx, r11
    rcx = v14299;

    // 0x1804bfe5a: mov r9, r11
    r9 = v14299;

    // 0x1804bfe75: add rdx, rax
    rdx = v14014;

    // 0x1804bfe78: mov rcx, r9
    rcx = v14339;

    // 0x1804bfe99: mov r8, qword ptr [rbp - 0x58]
    r8 = v11552;

    // 0x1804bfea4: mov rcx, r8
    rcx = v14400;

    // 0x1804bfeab: mov rdi, r8
    rdi = v14400;

    // 0x1804bfeb2: shr rdi, cl
    rdi = v14415;

    // 0x1804bfeb5: add rax, rdx
    rax = v14357;

    // 0x1804bfed3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11887;

    // 0x1804bfeef: sub r11, r9
    r11 = v14499;

    // 0x1804bfefc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v10557;

    // 0x1804bff03: mov rdi, rsi
    rdi = v14517;

    // 0x1804bff06: xor rdi, r14
    rdi = t217;

    // 0x1804bff09: imul rdi, r14
    rdi = t218;

    // 0x1804bff0d: mov rcx, rdi
    rcx = v14528;

    // 0x1804bff10: shr rcx, 0x3c
    rcx = t219;

    // 0x1804bff14: mov rdx, rdi
    rdx = v14528;

    // 0x1804bff17: shr rdx, 0x20
    rdx = t220;

    // 0x1804bff1b: shr rdx, cl
    rdx = t221;

    // 0x1804bff28: mov r10, rsi
    r10 = v14517;

    // 0x1804bff2b: xor r10, r8
    r10 = t222;

    // 0x1804bff2e: imul r10, r8
    r10 = t223;

    // 0x1804bff32: mov rcx, r10
    rcx = v14568;

    // 0x1804bff35: shr rcx, 0x3c
    rcx = t224;

    // 0x1804bff39: mov rbx, r10
    rbx = v14568;

    // 0x1804bff3c: shr rbx, 0x20
    rbx = t225;

    // 0x1804bff40: shr rbx, cl
    rbx = t226;

    // 0x1804bff43: xor rdx, rdi
    rdx = t227;

    // 0x1804bff46: imul rdx, r14
    rdx = t228;

    // 0x1804bff4a: xor rbx, r10
    rbx = t229;

    // 0x1804bff4d: imul rbx, r8
    rbx = t230;

    // 0x1804bff54: mov r10, r13
    r10 = v13738;

    // 0x1804bff65: xor rbx, rdx
    rbx = t231;

    // 0x1804bff75: sete r14b
    r14 = t232;

    // 0x1804bff87: mov rdi, rsi
    rdi = v14517;

    // 0x1804bff8a: mov r15, rsi
    r15 = v14517;

    // 0x1804bff8d: xor rdi, rbx
    rdi = t233;

    // 0x1804bff90: imul rdi, rbx
    rdi = t234;

    // 0x1804bff94: mov rcx, rdi
    rcx = v14683;

    // 0x1804bff97: shr rcx, 0x3c
    rcx = t235;

    // 0x1804bff9b: mov r8, rdi
    r8 = v14683;

    // 0x1804bff9e: shr r8, 0x20
    r8 = t236;

    // 0x1804bffa2: shr r8, cl
    r8 = t237;

    // 0x1804bffa5: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12239;

    // 0x1804bffac: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v12258;

    // 0x1804bffb3: mov r13, qword ptr [rbp - 0xa8]
    r13 = v12387;

    // 0x1804bffbe: xor r8, rdi
    r8 = t238;

    // 0x1804bffc1: imul r8, rbx
    r8 = t239;

    // 0x1804bffc5: xor r8, rdx
    r8 = t240;

    // 0x1804bffd7: sete sil
    rsi = t241;

    // 0x1804bffeb: mov rdi, r15
    rdi = v14674;

    // 0x1804bffee: xor rdi, rbx
    rdi = t242;

    // 0x1804bfff1: imul rdi, rbx
    rdi = t243;

    // 0x1804bfff5: mov rcx, rdi
    rcx = v14784;

    // 0x1804bfff8: shr rcx, 0x3c
    rcx = t244;

    // 0x1804bfffc: mov r8, rdi
    r8 = v14784;

    // 0x1804bffff: shr r8, 0x20
    r8 = t245;

    // 0x1804c0003: shr r8, cl
    r8 = t246;

    // 0x1804c0006: xor r8, rdi
    r8 = t247;

    // 0x1804c0009: imul r8, rbx
    r8 = t248;

    // 0x1804c000d: mov ebx, r14d
    rbx = t249;

    // 0x1804c0010: and bl, sil
    rbx = t250;

    // 0x1804c0013: and bl, r10b
    rbx = t251;

    // 0x1804c0016: xor r8, rdx
    r8 = t252;

    // 0x1804c0028: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13711;

    // 0x1804c002f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13740;

    // 0x1804c0033: mov r14, qword ptr [rdi + rcx]
    r14 = v5364;

    // 0x1804c0037: sete sil
    rsi = t253;

    // 0x1804c003b: mov r10d, esi
    r10 = t254;

    // 0x1804c004e: mov rdi, r15
    rdi = v14674;

    // 0x1804c0051: xor rdi, rsi
    rdi = t255;

    // 0x1804c0054: imul rdi, rsi
    rdi = t256;

    // 0x1804c0058: mov rcx, rdi
    rcx = v14894;

    // 0x1804c005b: shr rcx, 0x3c
    rcx = t257;

    // 0x1804c005f: mov r8, rdi
    r8 = v14894;

    // 0x1804c0062: shr r8, 0x20
    r8 = t258;

    // 0x1804c0066: shr r8, cl
    r8 = t259;

    // 0x1804c0069: xor r8, rdi
    r8 = t260;

    // 0x1804c006c: imul r8, rsi
    r8 = t261;

    // 0x1804c0070: xor r8, rdx
    r8 = t262;

    // 0x1804c007a: mov rcx, r8
    rcx = v14934;

    // 0x1804c007d: sub rcx, rax
    rcx = t263;

    // 0x1804c0080: sub rcx, r9
    rcx = v14954;

    // 0x1804c0083: sub rcx, r11
    rcx = v14962;

    // 0x1804c0090: add rdx, rcx
    rdx = t264;

    // 0x1804c009a: add rax, r9
    rax = v14988;

    // 0x1804c009d: add rax, r11
    rax = v14996;

    // 0x1804c00bc: add rcx, rdx
    rcx = v15014;

    // 0x1804c00c8: mov rsi, r14
    rsi = v14869;

    // 0x1804c00e8: mov r9, r14
    r9 = v14869;

    // 0x1804c010b: mov r8, rdi
    r8 = v15165;

    // 0x1804c0112: or rcx, r8
    rcx = v15120;

    // 0x1804c0155: or rcx, rax
    rcx = v15284;

    // 0x1804c0158: mov r15, qword ptr [rbp - 0x50]
    r15 = v10596;

    // 0x1804c018c: mov r8, rdx
    r8 = v15391;

    // 0x1804c0193: or rax, r8
    rax = v15401;

    // 0x1804c0196: mov r8, qword ptr [rbp - 0x90]
    r8 = v12771;

    // 0x1804c01a4: mov r10, r8
    r10 = v15417;

    // 0x1804c01cd: or rax, rdx
    rax = v15508;

    // 0x1804c01d8: add rax, rcx
    rax = v15291;

    // 0x1804c01db: mov r10, qword ptr [rbp - 0xe0]
    r10 = v10453;

    // 0x1804c01e2: sub r10, rax
    r10 = t265;

    // 0x1804c01e5: imul r10, qword ptr [rbp - 0x68]
    r10 = v15551;

    // 0x1804c01f4: mov r11, qword ptr [rbp - 0xa0]
    r11 = v12355;

    // 0x1804c0202: sub rcx, r10
    rcx = t266;

    // 0x1804c020d: sub r11, r10
    r11 = t267;

    // 0x1804c0210: sub r11, rcx
    r11 = v15599;

    // 0x1804c0218: mov rdx, r15
    rdx = v15298;

    // 0x1804c021e: sub rdx, r10
    rdx = t268;

    // 0x1804c0221: sub rdx, rcx
    rdx = v15629;

    // 0x1804c0224: sub rdx, r11
    rdx = v15637;

    // 0x1804c022c: mov esi, dword ptr [rbp - 0xf0]
    rsi = t269;

    // 0x1804c0238: mov rdi, rsi
    rdi = v15658;

    // 0x1804c023b: or rdi, r8
    rdi = t270;

    // 0x1804c023e: add r8, rsi
    r8 = t271;

    // 0x1804c0241: neg rdi
    rdi = t272;

    // 0x1804c0244: add rdi, rsi
    rdi = t273;

    // 0x1804c0247: add rdi, 0x1ff
    rdi = t274;

    // 0x1804c0254: seta r9b
    r9 = t275;

    // 0x1804c025b: sbb r9d, 0
    r9 = t276;

    // 0x1804c0269: and rdi, rsi
    rdi = t277;

    // 0x1804c026c: shl r9, 0x26
    r9 = t278;

    // 0x1804c0270: or rdi, r9
    rdi = t279;

    // 0x1804c027d: imul rsi, rdi
    rsi = t280;

    // 0x1804c0281: sub rdi, rax
    rdi = t281;

    // 0x1804c0284: sub rdi, r10
    rdi = t282;

    // 0x1804c0287: sub rsi, rax
    rsi = t283;

    // 0x1804c028a: sub rsi, r10
    rsi = t284;

    // 0x1804c028d: add r10, rax
    r10 = t285;

    // 0x1804c0290: sub rdi, rcx
    rdi = v15774;

    // 0x1804c0293: sub rsi, rcx
    rsi = v15790;

    // 0x1804c0296: mov rax, r10
    rax = v15798;

    // 0x1804c0299: add rax, rcx
    rax = v15822;

    // 0x1804c029c: sub rdi, r11
    rdi = v15806;

    // 0x1804c029f: sub rsi, r11
    rsi = v15814;

    // 0x1804c02a2: add rax, r11
    rax = v15824;

    // 0x1804c02a5: sub rdi, rdx
    rdi = v15832;

    // 0x1804c02a8: sub rsi, rdx
    rsi = v15840;

    // 0x1804c02ab: add rax, rdx
    rax = v15848;

    // 0x1804c02ae: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14630;

    // 0x1804c02b6: sub rsi, rdi
    rsi = v15864;

    // 0x1804c02b9: add rax, rdi
    rax = v15872;

    // 0x1804c02c0: add rax, rsi
    rax = v15894;

    // 0x1804c02df: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10505;

    // 0x1804c030a: mov r11, rcx
    r11 = v15933;

    // 0x1804c030d: mov r9, rcx
    r9 = v15933;

    // 0x1804c0322: mov r14, r8
    r14 = v15927;

    // 0x1804c0329: mov rax, r9
    rax = v15998;

    // 0x1804c0337: mov rcx, r8
    rcx = v15927;

    // 0x1804c0371: mov rdx, r9
    rdx = v15998;

    // 0x1804c0386: mov r15, r8
    r15 = v15927;

    // 0x1804c038d: mov rax, rdx
    rax = v16164;

    // 0x1804c03cb: mov r14, qword ptr [rbp - 0x58]
    r14 = v14869;

    // 0x1804c03cf: mov rdi, qword ptr [rbp - 0x150]
    rdi = v13999;

    // 0x1804c040d: or r12, r15
    r12 = v16414;

    // 0x1804c041a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10596;

    // 0x1804c041e: mov rsi, rdi
    rsi = v16430;

    // 0x1804c0421: xor rsi, rax
    rsi = v16428;

    // 0x1804c0428: mov rcx, rsi
    rcx = v16441;

    // 0x1804c042f: mov rdx, rsi
    rdx = v16441;

    // 0x1804c0446: xor rdi, rsi
    rdi = v16477;

    // 0x1804c044d: mov rcx, rdi
    rcx = v16486;

    // 0x1804c0454: mov r13, rdi
    r13 = v16486;

    // 0x1804c0486: mov r15, qword ptr [rbp - 0x80]
    r15 = v10222;

    // 0x1804c049a: mov r8, r15
    r8 = v16556;

    // 0x1804c04ab: mov rdx, r10
    rdx = v16548;

    // 0x1804c04c8: mov r8, r15
    r8 = v16556;

    // 0x1804c04fc: add rcx, rsi
    rcx = v16756;

    // 0x1804c04ff: imul rcx, qword ptr [rbp - 0x68]
    rcx = v16764;

    // 0x1804c0507: mov rax, qword ptr [rbp - 0x20]
    rax = v14270;

    // 0x1804c050b: or rax, qword ptr [rbp - 0x38]
    rax = v14022;

    // 0x1804c0516: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10479;

    // 0x1804c051d: sub rdi, rcx
    rdi = t286;

    // 0x1804c0524: mov rax, r14
    rax = v16312;

    // 0x1804c052a: sub rax, rdi
    rax = v16820;

    // 0x1804c052d: mov r10, qword ptr [rbp - 0x120]
    r10 = v10505;

    // 0x1804c0534: mov rdx, r10
    rdx = v16836;

    // 0x1804c053a: sub rdx, rdi
    rdx = v16840;

    // 0x1804c054e: sub rsi, rdi
    rsi = v16862;

    // 0x1804c0551: add rdi, rcx
    rdi = v16776;

    // 0x1804c0559: sub rdx, rax
    rdx = v16848;

    // 0x1804c055c: sub rsi, rax
    rsi = v16870;

    // 0x1804c055f: add rdi, rax
    rdi = v16878;

    // 0x1804c0567: sub rsi, rdx
    rsi = v16898;

    // 0x1804c056a: add rdi, rdx
    rdi = v16906;

    // 0x1804c0572: add rdi, rsi
    rdi = v16926;

    // 0x1804c057c: mov r15, qword ptr [rbp - 0x160]
    r15 = v13067;

    // 0x1804c0598: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v13133;

    // 0x1804c05a2: mov rdx, rcx
    rdx = v16995;

    // 0x1804c05a9: or r15, rdx
    r15 = v16969;

    // 0x1804c05b9: mov rdi, qword ptr [rbp - 0x158]
    rdi = v13219;

    // 0x1804c05c9: or r15, rdx
    r15 = v17053;

    // 0x1804c05cc: mov rcx, rsi
    rcx = v16993;

    // 0x1804c05d3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v13088;

    // 0x1804c05da: or r12, rcx
    r12 = v17076;

    // 0x1804c05dd: mov rcx, rdi
    rcx = v17036;

    // 0x1804c05e7: or r12, rcx
    r12 = v17094;

    // 0x1804c0607: mov rcx, r10
    rcx = v16836;

    // 0x1804c0616: mov r10, r14
    r10 = v17119;

    // 0x1804c063b: mov rdi, r14
    rdi = v17119;

    // 0x1804c0670: mov r11, r14
    r11 = v17119;

    // 0x1804c06a7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v9796;

    // 0x1804c06ae: mov rsi, qword ptr [rbp - 0x60]
    rsi = v15046;

    // 0x1804c06b5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v15906;

    // 0x1804c06c0: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v16938;

    // 0x1804c0709: add r12, r15
    r12 = v17060;

    // 0x1804c070c: mov rsi, qword ptr [rbp - 0x170]
    rsi = v10977;

    // 0x1804c0713: or rsi, qword ptr [rbp - 0x178]
    rsi = v10873;

    // 0x1804c071a: mov rax, qword ptr [rbp - 0x38]
    rax = v14022;

    // 0x1804c071e: mov r15, qword ptr [rbp - 0x18]
    r15 = v14630;

    // 0x1804c0722: or rax, r15
    rax = v17565;

    // 0x1804c0725: mov rdi, qword ptr [rbp - 0x10]
    rdi = v15024;

    // 0x1804c0729: or rax, rdi
    rax = v17574;

    // 0x1804c072c: mov rdx, qword ptr [rbp - 0x180]
    rdx = v10775;

    // 0x1804c0733: or rdx, rax
    rdx = v17576;

    // 0x1804c0736: or rdx, rsi
    rdx = v17556;

    // 0x1804c0739: mov r13, qword ptr [rbp - 0x20]
    r13 = v14270;

    // 0x1804c073d: or rdx, r13
    rdx = v17599;

    // 0x1804c0740: mov r8, qword ptr [rbp - 0x30]
    r8 = v14475;

    // 0x1804c0744: or rdx, r8
    rdx = v17608;

    // 0x1804c0747: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v10518;

    // 0x1804c074e: sub rsi, rcx
    rsi = t287;

    // 0x1804c0755: add rsi, rcx
    rsi = v17539;

    // 0x1804c075f: mov rdx, rcx
    rdx = v17539;

    // 0x1804c0765: mov r10, qword ptr [rbp - 0x68]
    r10 = v10994;

    // 0x1804c0769: imul rdx, r10
    rdx = v17652;

    // 0x1804c076d: mov r11, qword ptr [rbp - 0x188]
    r11 = v10492;

    // 0x1804c0774: sub r11, r12
    r11 = t288;

    // 0x1804c0777: sub r11, rdx
    r11 = t289;

    // 0x1804c077a: mov rbx, qword ptr [rbp - 0x98]
    rbx = v16786;

    // 0x1804c0785: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10557;

    // 0x1804c078c: sub rcx, r12
    rcx = t290;

    // 0x1804c078f: sub rcx, rdx
    rcx = t291;

    // 0x1804c0792: sub rcx, r11
    rcx = v17700;

    // 0x1804c0799: mov r8, rcx
    r8 = v17716;

    // 0x1804c07a6: mov r14, qword ptr [rbp - 0x118]
    r14 = v10237;

    // 0x1804c07b6: sub rcx, r11
    rcx = v17741;

    // 0x1804c07b9: sub rcx, r8
    rcx = v17749;

    // 0x1804c07c9: or rdi, r15
    rdi = v17565;

    // 0x1804c07d3: add rdx, r11
    rdx = v17786;

    // 0x1804c07d6: add rdx, r8
    rdx = v17794;

    // 0x1804c07e2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v14869;

    // 0x1804c07e9: add rdx, rsi
    rdx = v17802;

    // 0x1804c07ec: mov r12, qword ptr [rbp - 0x128]
    r12 = v9796;

    // 0x1804c07fb: mov r11, qword ptr [rbp - 0x50]
    r11 = v10596;

    // 0x1804c07ff: mov rsi, r11
    rsi = v17857;

    // 0x1804c080d: add rsi, rdi
    rsi = v17829;

    // 0x1804c0810: mov rdx, r11
    rdx = v17857;

    // 0x1804c0816: imul rdx, r10
    rdx = v17890;

    // 0x1804c081a: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10224;

    // 0x1804c0821: mov rdi, r9
    rdi = v17902;

    // 0x1804c0824: sub rdi, rsi
    rdi = t292;

    // 0x1804c0827: sub rdi, rdx
    rdi = t293;

    // 0x1804c083b: mov r8, qword ptr [rbp - 0x80]
    r8 = v10222;

    // 0x1804c0848: sub r8, rdi
    r8 = v17953;

    // 0x1804c084b: mov rcx, r8
    rcx = v17961;

    // 0x1804c0864: shr r9, cl
    r9 = t294;

    // 0x1804c0871: imul rcx, r9
    rcx = t295;

    // 0x1804c0875: sub r9, rsi
    r9 = t296;

    // 0x1804c0878: sub r9, rdx
    r9 = t297;

    // 0x1804c087b: sub rcx, rsi
    rcx = t298;

    // 0x1804c087e: sub rcx, rdx
    rcx = t299;

    // 0x1804c0884: sub r9, rdi
    r9 = v18019;

    // 0x1804c0887: sub rcx, rdi
    rcx = v18035;

    // 0x1804c088a: add rdx, rdi
    rdx = v17922;

    // 0x1804c088d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v14475;

    // 0x1804c0895: sub r9, r8
    r9 = v18051;

    // 0x1804c0898: sub rcx, r8
    rcx = v18059;

    // 0x1804c089b: add rdx, r8
    rdx = v18077;

    // 0x1804c08a2: sub rcx, r9
    rcx = v18089;

    // 0x1804c08a5: add rdx, r9
    rdx = v18105;

    // 0x1804c08a8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v15024;

    // 0x1804c08b0: add rdx, rcx
    rdx = v18127;

    // 0x1804c08bb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v17631;

    // 0x1804c08dc: or rax, r13
    rax = v17599;

    // 0x1804c08df: or rax, rbx
    rax = v18075;

    // 0x1804c08e6: add rcx, qword ptr [rbp - 0xa0]
    rcx = v15927;

    // 0x1804c08f5: mov rcx, qword ptr [rbp - 0x190]
    rcx = v10434;

    // 0x1804c08fc: sub rcx, qword ptr [rbp - 0x198]
    rcx = t300;

    // 0x1804c0903: or rax, r10
    rax = v17660;

    // 0x1804c0906: imul rax, rcx
    rax = v18208;

    // 0x1804c090a: add rax, qword ptr [rbp - 0x1a0]
    rax = t301;

    // 0x1804c0927: mov rcx, r11
    rcx = v17857;

    // 0x1804c092a: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v10544;

    // 0x1804c0931: sub rcx, rdx
    rcx = v18252;

    // 0x1804c0938: sub rax, rdx
    rax = v18248;

    // 0x1804c093b: add rdx, rcx
    rdx = v18264;

    // 0x1804c093e: sub rax, rcx
    rax = v18268;

    // 0x1804c0945: mov r11, rdi
    r11 = v18125;

    // 0x1804c0948: add rax, rdx
    rax = v18276;

    // 0x1804c0953: mov ecx, dword ptr [rbp - 0xa8]
    rcx = t302;

    // 0x1804c0959: and cl, byte ptr [rbp - 1]
    rcx = t303;

    // 0x1804c095c: mov rdx, r14
    rdx = v17724;

    // 0x1804c0962: mov rax, qword ptr [rbp - 0x70]
    rax = v10337;

    // 0x1804c0966: and cl, al
    rcx = t304;

    // 0x1804c0968: mov esi, ecx
    rsi = t305;

    // 0x1804c096c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10265;

    // 0x1804c0978: mov esi, dword ptr [rbp - 0xb0]
    rsi = t306;

    // 0x1804c0991: mov rax, qword ptr [rbp - 0x168]
    rax = v11872;

    // 0x1804c09bd: mov rcx, rax
    rcx = v18453;

    // 0x1804c09c0: add rdx, rsi
    rdx = v18447;

    // 0x1804c09cd: add rcx, rax
    rcx = v18468;

    // 0x1804c09da: adc rsi, rdx
    rsi = v18478;

    // 0x1804c09dd: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v10583;

    // 0x1804c09e8: mov rax, rcx
    rax = v18470;

    // 0x1804c09ee: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v10570;

    // 0x1804c09f9: add rdx, rdi
    rdx = v18503;

    // 0x1804c09fc: add rdx, rsi
    rdx = v18490;

    // 0x1804c0a24: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v14934;

    // 0x1804c0a2b: sub rdx, rax
    rdx = v18559;

    // 0x1804c0a38: add rcx, rdx
    rcx = t307;

    // 0x1804c0a3b: add rax, qword ptr [rbp - 0x138]
    rax = v10209;

    // 0x1804c0a53: add rdx, rcx
    rdx = v18589;

    // 0x1804c0a68: imul rcx, r10
    rcx = v18620;

    // 0x1804c0a7d: imul rdx, r10
    rdx = v18634;

    // 0x1804c0a93: sub rdx, rax
    rdx = v18636;

    // 0x1804c0aa7: sub rdx, rsi
    rdx = v18654;

    // 0x1804c0abb: sub rdx, rdi
    rdx = v18676;

    // 0x1804c0acf: sub rdx, r8
    rdx = v18698;

    // 0x1804c0ae3: add rax, rcx
    rax = v18626;

    // 0x1804c0ae6: add rax, rsi
    rax = v18742;

    // 0x1804c0ae9: add rax, rdi
    rax = v18750;

    // 0x1804c0aec: add rax, r8
    rax = v18758;

    // 0x1804c0aef: add rax, r9
    rax = v18766;

    // 0x1804c0b0a: pop rbp
    rbp = v10182;

    // 0x1803a607c: mov rsp, r12
    rsp = v17844;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v17417;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17430;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v17836;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7960;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8093;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v18131;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v18150;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v18187;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v18227;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9071;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v18298;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9345;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v18840;

    // 0x18006d796: mov r8, rdx
    r8 = v18842;

    // 0x18006d79d: mov r15, r8
    r15 = v19004;

    // 0x18006d7a4: mov rcx, r8
    rcx = v19004;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d855: sub rax, r15
    rax = 0x8a0e206b2d222d35;

    // 0x18006d858: mov rcx, rdi
    rcx = v19083;

    // 0x18006d85b: mov rdx, rbx
    rdx = v19098;

    // 0x18006d862: pop rbx
    rbx = v18860;

    // 0x18006d863: pop rdi
    rdi = v18826;

    // 0x18006d864: pop rsi
    rsi = v18868;

    // 0x18006d865: pop r12
    r12 = v18862;

    // 0x18006d867: pop r13
    r13 = v18872;

    // 0x18006d869: pop r14
    r14 = v18852;

    // 0x18006d86b: pop r15
    r15 = v18848;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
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
    *(uint8_t*)0x7fff001fee7f = t315;
    *(uint8_t*)0x7fff001fee7e = t316;
    *(uint8_t*)0x7fff001fee7d = t317;
    *(uint8_t*)0x7fff001fee7c = t318;
    *(uint8_t*)0x7fff001fee7b = t319;
    *(uint8_t*)0x7fff001fee7a = t320;
    *(uint8_t*)0x7fff001fee79 = t321;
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
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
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
    *(uint8_t*)0x7fff001feebf = t329;
    *(uint8_t*)0x7fff001feebe = t330;
    *(uint8_t*)0x7fff001feebd = t331;
    *(uint8_t*)0x7fff001feebc = t332;
    *(uint8_t*)0x7fff001feebb = t333;
    *(uint8_t*)0x7fff001feeba = t334;
    *(uint8_t*)0x7fff001feeb9 = t335;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t336;
    *(uint8_t*)0x7fff001feec6 = t337;
    *(uint8_t*)0x7fff001feec5 = t338;
    *(uint8_t*)0x7fff001feec4 = t339;
    *(uint8_t*)0x7fff001feec3 = t340;
    *(uint8_t*)0x7fff001feec2 = t341;
    *(uint8_t*)0x7fff001feec1 = t342;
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
    *(uint8_t*)0x7fff001feee7 = t343;
    *(uint8_t*)0x7fff001feee6 = t344;
    *(uint8_t*)0x7fff001feee5 = t345;
    *(uint8_t*)0x7fff001feee4 = t346;
    *(uint8_t*)0x7fff001feee3 = t347;
    *(uint8_t*)0x7fff001feee2 = t348;
    *(uint8_t*)0x7fff001feee1 = t349;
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
    *(uint8_t*)0x7fff001feeff = t350;
    *(uint8_t*)0x7fff001feefe = t351;
    *(uint8_t*)0x7fff001feefd = t352;
    *(uint8_t*)0x7fff001feefc = t353;
    *(uint8_t*)0x7fff001feefb = t354;
    *(uint8_t*)0x7fff001feefa = t355;
    *(uint8_t*)0x7fff001feef9 = t356;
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
    *(uint8_t*)0x7fff001fef0f = t357;
    *(uint8_t*)0x7fff001fef0e = t358;
    *(uint8_t*)0x7fff001fef0d = t359;
    *(uint8_t*)0x7fff001fef0c = t360;
    *(uint8_t*)0x7fff001fef0b = t361;
    *(uint8_t*)0x7fff001fef0a = t362;
    *(uint8_t*)0x7fff001fef09 = t363;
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
    *(uint8_t*)0x7fff001fef37 = t364;
    *(uint8_t*)0x7fff001fef36 = t365;
    *(uint8_t*)0x7fff001fef35 = t366;
    *(uint8_t*)0x7fff001fef34 = t367;
    *(uint8_t*)0x7fff001fef33 = t368;
    *(uint8_t*)0x7fff001fef32 = t369;
    *(uint8_t*)0x7fff001fef31 = t370;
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
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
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
    *(uint8_t*)0x7fff001fef7f = t378;
    *(uint8_t*)0x7fff001fef7e = t379;
    *(uint8_t*)0x7fff001fef7d = t380;
    *(uint8_t*)0x7fff001fef7c = t381;
    *(uint8_t*)0x7fff001fef7b = t382;
    *(uint8_t*)0x7fff001fef7a = t383;
    *(uint8_t*)0x7fff001fef79 = t384;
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
    *(uint8_t*)0x7fff001fefbf = t385;
    *(uint8_t*)0x7fff001fefbe = t386;
    *(uint8_t*)0x7fff001fefbd = t387;
    *(uint8_t*)0x7fff001fefbc = t388;
    *(uint8_t*)0x7fff001fefbb = t389;
    *(uint8_t*)0x7fff001fefba = t390;
    *(uint8_t*)0x7fff001fefb9 = t391;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f577d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801bc0d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801bc0e0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801bc0f5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180e9d3ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e9d3de: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe31015b4e88e1201;

    // 0x180e9d3e1: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180e9d3f2: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe31015b4e88e1202;

    // 0x180e9d430: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v2905;

    // 0x180e9d444: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v2925;

    // 0x180e9d454: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v2946;

    // 0x180e9d482: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v2988;

    // 0x180e9d48e: mov qword ptr [rbp - 0x1a0], rsi
    *(uint64_t*)0x7fff001fec90 = v3001;

    // 0x180e9d49a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t392;
    *(uint8_t*)0x7fff001fed76 = t393;
    *(uint8_t*)0x7fff001fed75 = t394;
    *(uint8_t*)0x7fff001fed74 = t395;
    *(uint8_t*)0x7fff001fed73 = t396;
    *(uint8_t*)0x7fff001fed72 = t397;
    *(uint8_t*)0x7fff001fed71 = t398;
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x180e9d4a9: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t399;
    *(uint8_t*)0x7fff001fed7e = t400;
    *(uint8_t*)0x7fff001fed7d = t401;
    *(uint8_t*)0x7fff001fed7c = t402;
    *(uint8_t*)0x7fff001fed7b = t403;
    *(uint8_t*)0x7fff001fed7a = t404;
    *(uint8_t*)0x7fff001fed79 = t405;
    *(uint64_t*)0x7fff001fed78 = v3027;

    // 0x180e9d4b8: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v3040;

    // 0x180e9d4c7: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t406;
    *(uint8_t*)0x7fff001fecd6 = t407;
    *(uint8_t*)0x7fff001fecd5 = t408;
    *(uint8_t*)0x7fff001fecd4 = t409;
    *(uint8_t*)0x7fff001fecd3 = t410;
    *(uint8_t*)0x7fff001fecd2 = t411;
    *(uint8_t*)0x7fff001fecd1 = t412;
    *(uint64_t*)0x7fff001fecd0 = v3053;

    // 0x180e9d4d6: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t413;
    *(uint8_t*)0x7fff001fecce = t414;
    *(uint8_t*)0x7fff001feccd = t415;
    *(uint8_t*)0x7fff001feccc = t416;
    *(uint8_t*)0x7fff001feccb = t417;
    *(uint8_t*)0x7fff001fecca = t418;
    *(uint8_t*)0x7fff001fecc9 = t419;
    *(uint64_t*)0x7fff001fecc8 = v3066;

    // 0x180e9d4e5: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v3079;

    // 0x180e9d4f4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t420;
    *(uint8_t*)0x7fff001fed6e = t421;
    *(uint8_t*)0x7fff001fed6d = t422;
    *(uint8_t*)0x7fff001fed6c = t423;
    *(uint8_t*)0x7fff001fed6b = t424;
    *(uint8_t*)0x7fff001fed6a = t425;
    *(uint8_t*)0x7fff001fed69 = t426;
    *(uint64_t*)0x7fff001fed68 = v3092;

    // 0x180e9d503: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v3105;

    // 0x180e9d512: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v3118;

    // 0x180e9d521: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v3131;

    // 0x180e9d53a: movdqu xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x180e9d577: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v3205;

    // 0x180e9d581: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t427;
    *(uint8_t*)0x7fff001fed06 = t428;
    *(uint8_t*)0x7fff001fed05 = t429;
    *(uint8_t*)0x7fff001fed04 = t430;
    *(uint8_t*)0x7fff001fed03 = t431;
    *(uint8_t*)0x7fff001fed02 = t432;
    *(uint8_t*)0x7fff001fed01 = t433;
    *(uint64_t*)0x7fff001fed00 = v3220;

    // 0x180e9d599: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x95a72eaa2bdb02a4;

    // 0x180e9d5a3: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3260;

    // 0x180e9d612: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v3381;

    // 0x180e9d64e: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x180e9d655: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2855;

    // 0x180e9d66d: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x180e9d682: mov qword ptr [rbp - 0x158], r11
    *(uint64_t*)0x7fff001fecd8 = v3534;

    // 0x180e9d6a0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3558;

    // 0x180e9d6cd: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v3595;

    // 0x180e9d6df: cmp r9, r8
    *(bytes<0>*)<sym> = v3649;

    // 0x180e9d6e6: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e9d6fc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3690;

    // 0x180e9d788: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v3729;

    // 0x180e9d7b1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3836;

    // 0x180e9d7c7: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3945;

    // 0x180e9d80d: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4025;

    // 0x180e9d81e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4047;

    // 0x180e9d873: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v2849;

    // 0x180e9d8b9: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4236;

    // 0x180e9d8cb: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4267;

    // 0x180e9d8d5: cmp r8, r9
    *(bytes<0>*)<sym> = v4227;

    // 0x180e9d8de: cmp r8, rsi
    *(bytes<0>*)<sym> = v4227;

    // 0x180e9d908: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v4365;

    // 0x180e9d926: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4408;

    // 0x180e9d954: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4456;

    // 0x180e9d974: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4496;

    // 0x180e9d9b5: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t434;
    *(uint8_t*)0x7fff001fed8e = t435;
    *(uint8_t*)0x7fff001fed8d = t436;
    *(uint8_t*)0x7fff001fed8c = t437;
    *(uint8_t*)0x7fff001fed8b = t438;
    *(uint8_t*)0x7fff001fed8a = t439;
    *(uint8_t*)0x7fff001fed89 = t440;
    *(uint64_t*)0x7fff001fed88 = v4513;

    // 0x180e9d9c5: cmp r10, r8
    *(bytes<0>*)<sym> = t441;

    // 0x180e9d9c8: adc edx, 0
    *(bytes<0>*)<sym> = t442;

    // 0x180e9d9cb: cmp r8, 1
    *(bytes<0>*)<sym> = t443;

    // 0x180e9d9cf: adc edx, -1
    *(bytes<0>*)<sym> = t444;

    // 0x180e9d9d2: mov qword ptr [rcx + r14], r11
    *(uint64_t*)0x7fff001fec88 = v4396;

    // 0x180e9d9d6: sub edx, esi
    *(bytes<0>*)<sym> = t445;

    // 0x180e9d9da: shr ecx, 0x1e
    *(bytes<0>*)<sym> = t446;

    // 0x180e9d9dd: and ecx, 1
    *(bytes<0>*)<sym> = t447;

    // 0x180e9d9eb: xor ebx, r8d
    *(bytes<0>*)<sym> = t448;

    // 0x180e9d9ee: mov r14d, r8d
    *(bytes<0>*)<sym> = t449;

    // 0x180e9da01: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180e9dafd: movzx eax, r8b
    *(bytes<0>*)<sym> = t450;
    *(bytes<0>*)<sym> = t451;

    // 0x180e9db01: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t452;
    *(uint8_t*)0x7fff001fedb6 = t453;
    *(uint8_t*)0x7fff001fedb5 = t454;
    *(uint8_t*)0x7fff001fedb4 = t455;
    *(uint8_t*)0x7fff001fedb3 = t456;
    *(uint8_t*)0x7fff001fedb2 = t457;
    *(uint8_t*)0x7fff001fedb1 = t458;
    *(uint64_t*)0x7fff001fedb0 = v5029;

    // 0x180e9db46: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5108;

    // 0x180e9dbb1: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v5239;

    // 0x180e9dbe5: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v5301;

    // 0x180e9dbef: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9dbfd: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9dc0d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x1;
    *(uint8_t*)0x7fff001fed32 = 0x25;
    *(uint8_t*)0x7fff001fed31 = 0xbb;
    *(uint64_t*)0x7fff001fed30 = v5364;

    // 0x180e9dc17: cmp rcx, rdi
    *(bytes<0>*)<sym> = v5274;

    // 0x180e9dc23: cmp rcx, rax
    *(bytes<0>*)<sym> = v5274;

    // 0x180e9dc30: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v5444;

    // 0x180e9dcb4: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5614;

    // 0x180e9dcee: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9dcf6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9dd12: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v5157;

    // 0x180e9dd49: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5816;

    // 0x180e9dd54: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5836;

    // 0x180e9dd60: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9dd6c: cmp rcx, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9dd80: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5761;

    // 0x180e9deb3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa636ba9fcbbd1e26;

    // 0x180e9dec3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6303;

    // 0x180e9defb: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v6374;

    // 0x180e9e01a: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0xec;

    // 0x180e9e024: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v6712;

    // 0x180e9e04d: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v6464;

    // 0x180e9e065: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6780;

    // 0x180e9e076: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t459;
    *(uint8_t*)0x7fff001fee2e = t459;

    // 0x180e9e0a9: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t460;
    *(uint8_t*)0x7fff001fed3e = t461;
    *(uint8_t*)0x7fff001fed3d = t462;
    *(uint8_t*)0x7fff001fed3c = t463;
    *(uint8_t*)0x7fff001fed3b = t464;
    *(uint8_t*)0x7fff001fed3a = t465;
    *(uint8_t*)0x7fff001fed39 = t466;
    *(uint64_t*)0x7fff001fed38 = v6868;

    // 0x180e9e0cc: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6922;

    // 0x180e9e0d8: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v6944;

    // 0x180e9e158: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v7088;

    // 0x180e9e170: cmp rax, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x180e9e173: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t468;
    *(uint8_t*)0x7fff001fee2f = t468;

    // 0x180e9e1ab: mov qword ptr [r8 + rcx], r13
    *(uint64_t*)0x7fff001fec88 = v7170;

    // 0x180e9e1c3: cmp rsi, rax
    *(bytes<0>*)<sym> = t469;

    // 0x180e9e207: mov qword ptr [rcx + r13], r12
    *(uint64_t*)0x7fff001fec88 = v6207;

    // 0x180e9e21f: cmp rsi, rax
    *(bytes<0>*)<sym> = t470;

    // 0x180e9e29e: movzx ecx, r8b
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x180e9e2ac: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7475;

    // 0x180e9e2ba: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7494;

    // 0x180e9e2ed: movzx ecx, cl
    *(bytes<0>*)<sym> = t473;
    *(bytes<0>*)<sym> = t474;

    // 0x180e9e391: cmp r11, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9e39f: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9e45d: mov qword ptr [rcx], r9
    *(uint64_t*)0x7fff001fee40 = v7998;

    // 0x180e9e460: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t475;
    *(uint8_t*)0x7fff001feebe = t476;
    *(uint8_t*)0x7fff001feebd = t477;
    *(uint8_t*)0x7fff001feebc = t478;
    *(uint8_t*)0x7fff001feebb = t479;
    *(uint8_t*)0x7fff001feeba = t480;
    *(uint8_t*)0x7fff001feeb9 = t481;
    *(uint64_t*)0x7fff001feeb8 = v7580;

    // 0x180e9e464: mov qword ptr [rcx + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v7960;

    // 0x180e9e47d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8048;

    // 0x180e9e498: mov qword ptr [rsi + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8093;

    // 0x180e9e559: cmp r14, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9e567: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9e60f: mov qword ptr [rcx + 0xf8], rdi
    *(uint64_t*)0x7fff001fef38 = v8500;

    // 0x180e9e690: cmp r9, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9e69a: cmp r14d, 0x39e1b6cf
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9e6ac: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8738;

    // 0x180e9e71c: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t482;
    *(uint8_t*)0x7fff001fef66 = t483;
    *(uint8_t*)0x7fff001fef65 = t484;
    *(uint8_t*)0x7fff001fef64 = t485;
    *(uint8_t*)0x7fff001fef63 = t486;
    *(uint8_t*)0x7fff001fef62 = t487;
    *(uint8_t*)0x7fff001fef61 = t488;
    *(uint64_t*)0x7fff001fef60 = v8884;

    // 0x180e9e7a9: mov qword ptr [r14 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v9071;

    // 0x180e9e83b: mov qword ptr [r14 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v9260;

    // 0x180e9e9f0: movzx edx, dl
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x180e9ea29: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t491;
    *(uint8_t*)0x7fff001fefbe = t492;
    *(uint8_t*)0x7fff001fefbd = t493;
    *(uint8_t*)0x7fff001fefbc = t494;
    *(uint8_t*)0x7fff001fefbb = t495;
    *(uint8_t*)0x7fff001fefba = t496;
    *(uint8_t*)0x7fff001fefb9 = t497;
    *(uint64_t*)0x7fff001fefb8 = v9345;

    // 0x180e9ea3d: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v9833;

    // 0x180e9ea45: mov qword ptr [r12 + 0x180], r10
    *(uint64_t*)0x7fff001fefc0 = v9825;

    // 0x180e9eac6: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9975;

    // 0x1804bf215: push rbp
    *(uint8_t*)0x7fff001fee37 = t498;
    *(uint8_t*)0x7fff001fee36 = t499;
    *(uint8_t*)0x7fff001fee35 = t500;
    *(uint8_t*)0x7fff001fee34 = t501;
    *(uint8_t*)0x7fff001fee33 = t502;
    *(uint8_t*)0x7fff001fee32 = t503;
    *(uint8_t*)0x7fff001fee31 = t504;
    *(uint64_t*)0x7fff001fee30 = v10182;

    // 0x1804bf224: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x2e;
    *(uint8_t*)0x7fff001fecfe = 0x11;
    *(uint8_t*)0x7fff001fecfd = 0xd3;
    *(uint8_t*)0x7fff001fecfc = 0xfe;
    *(uint8_t*)0x7fff001fecfb = 0x79;
    *(uint8_t*)0x7fff001fecfa = 0xd9;
    *(uint8_t*)0x7fff001fecf9 = 0x18;
    *(uint64_t*)0x7fff001fecf8 = v10209;

    // 0x1804bf23b: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t505;
    *(uint8_t*)0x7fff001fed46 = t506;
    *(uint8_t*)0x7fff001fed45 = t507;
    *(uint8_t*)0x7fff001fed44 = t508;
    *(uint8_t*)0x7fff001fed43 = t509;
    *(uint8_t*)0x7fff001fed42 = t510;
    *(uint8_t*)0x7fff001fed41 = t511;
    *(uint64_t*)0x7fff001fed40 = v10224;

    // 0x1804bf264: cmp r10, rax
    *(bytes<0>*)<sym> = 0xddab3ee34e62e3b8;

    // 0x1804bf278: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10269;

    // 0x1804bf290: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10265;

    // 0x1804bf2a0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x843a69b92b3f0b9c;

    // 0x1804bf2a9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10337;

    // 0x1804bf2c1: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x35;
    *(uint8_t*)0x7fff001fec9e = 0x56;
    *(uint8_t*)0x7fff001fec9d = 0x51;
    *(uint8_t*)0x7fff001fec9c = 0x4f;
    *(uint8_t*)0x7fff001fec9b = 0x93;
    *(uint8_t*)0x7fff001fec9a = 0x97;
    *(uint8_t*)0x7fff001fec99 = 0xf;
    *(uint64_t*)0x7fff001fec98 = v10241;

    // 0x1804bf2e2: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xf0;
    *(uint64_t*)0x7fff001fec90 = v10407;

    // 0x1804bf2f4: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t512;
    *(uint8_t*)0x7fff001feca6 = t513;
    *(uint8_t*)0x7fff001feca5 = t514;
    *(uint8_t*)0x7fff001feca4 = t515;
    *(uint8_t*)0x7fff001feca3 = t516;
    *(uint8_t*)0x7fff001feca2 = t517;
    *(uint8_t*)0x7fff001feca1 = t518;
    *(uint64_t*)0x7fff001feca0 = v10434;

    // 0x1804bf300: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t519;
    *(uint8_t*)0x7fff001fed56 = t520;
    *(uint8_t*)0x7fff001fed55 = t521;
    *(uint8_t*)0x7fff001fed54 = t522;
    *(uint8_t*)0x7fff001fed53 = t523;
    *(uint8_t*)0x7fff001fed52 = t524;
    *(uint8_t*)0x7fff001fed51 = t525;
    *(uint64_t*)0x7fff001fed50 = v10453;

    // 0x1804bf30c: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x7f;
    *(uint8_t*)0x7fff001fec72 = 0xff;
    *(uint8_t*)0x7fff001fec71 = 0xb6;
    *(uint64_t*)0x7fff001fec70 = v10466;

    // 0x1804bf318: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t526;
    *(uint8_t*)0x7fff001fed4e = t527;
    *(uint8_t*)0x7fff001fed4d = t528;
    *(uint8_t*)0x7fff001fed4c = t529;
    *(uint8_t*)0x7fff001fed4b = t530;
    *(uint8_t*)0x7fff001fed4a = t531;
    *(uint8_t*)0x7fff001fed49 = t532;
    *(uint64_t*)0x7fff001fed48 = v10479;

    // 0x1804bf327: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t533;
    *(uint8_t*)0x7fff001fecae = t534;
    *(uint8_t*)0x7fff001fecad = t535;
    *(uint8_t*)0x7fff001fecac = t536;
    *(uint8_t*)0x7fff001fecab = t537;
    *(uint8_t*)0x7fff001fecaa = t538;
    *(uint8_t*)0x7fff001feca9 = t539;
    *(uint64_t*)0x7fff001feca8 = v10492;

    // 0x1804bf336: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10505;

    // 0x1804bf345: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t540;
    *(uint8_t*)0x7fff001fed3e = t541;
    *(uint8_t*)0x7fff001fed3d = t542;
    *(uint8_t*)0x7fff001fed3c = t543;
    *(uint8_t*)0x7fff001fed3b = t544;
    *(uint8_t*)0x7fff001fed3a = t545;
    *(uint8_t*)0x7fff001fed39 = t546;
    *(uint64_t*)0x7fff001fed38 = v10518;

    // 0x1804bf354: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x50;
    *(uint8_t*)0x7fff001fed06 = 0x9;
    *(uint8_t*)0x7fff001fed05 = 0xe8;
    *(uint8_t*)0x7fff001fed04 = 0x54;
    *(uint8_t*)0x7fff001fed03 = 0x37;
    *(uint8_t*)0x7fff001fed02 = 0x93;
    *(uint8_t*)0x7fff001fed01 = 0xb4;
    *(uint64_t*)0x7fff001fed00 = v10531;

    // 0x1804bf363: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10544;

    // 0x1804bf372: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t547;
    *(uint8_t*)0x7fff001fed5e = t548;
    *(uint8_t*)0x7fff001fed5d = t549;
    *(uint8_t*)0x7fff001fed5c = t550;
    *(uint8_t*)0x7fff001fed5b = t551;
    *(uint8_t*)0x7fff001fed5a = t552;
    *(uint8_t*)0x7fff001fed59 = t553;
    *(uint64_t*)0x7fff001fed58 = v10557;

    // 0x1804bf381: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v10570;

    // 0x1804bf390: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10583;

    // 0x1804bf3b2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10609;

    // 0x1804bf439: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10775;

    // 0x1804bf46f: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v10737;

    // 0x1804bf485: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10873;

    // 0x1804bf4cf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bf4d5: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10977;

    // 0x1804bf4e6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10994;

    // 0x1804bf4f8: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x54;
    *(uint8_t*)0x7fff001fed1e = 0x38;
    *(uint8_t*)0x7fff001fed1d = 0x9b;
    *(uint8_t*)0x7fff001fed1c = 0x63;
    *(uint8_t*)0x7fff001fed1b = 0xc4;
    *(uint8_t*)0x7fff001fed1a = 0x54;
    *(uint8_t*)0x7fff001fed19 = 0xe2;
    *(uint64_t*)0x7fff001fed18 = v10237;

    // 0x1804bf52c: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v10222;

    // 0x1804bf575: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11182;

    // 0x1804bf599: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v9796;

    // 0x1804bf5a5: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0xfeda4414;

    // 0x1804bf5b0: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10596;

    // 0x1804bf5d0: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bf5d8: test edi, edi
    *(bytes<0>*)<sym> = 0xeda4414;

    // 0x1804bf604: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bf61b: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bf625: test r8d, r8d
    *(bytes<0>*)<sym> = 0xfffffff;

    // 0x1804bf6bf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9476220bdbdffcaa;

    // 0x1804bf6d3: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11552;

    // 0x1804bf6fc: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v11646;

    // 0x1804bf70d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6310626526f8b028;

    // 0x1804bf717: mov dword ptr [rbp - 0x110], r14d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1804bf757: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5bc7640d77d1e789;

    // 0x1804bf764: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11872;

    // 0x1804bf778: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11887;

    // 0x1804bf7ba: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v11176;

    // 0x1804bf7cf: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1804bf7ed: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001fed2f = t554;
    *(uint8_t*)0x7fff001fed2e = t555;
    *(uint8_t*)0x7fff001fed2d = t556;
    *(uint8_t*)0x7fff001fed2c = t557;
    *(uint8_t*)0x7fff001fed2b = t558;
    *(uint8_t*)0x7fff001fed2a = t559;
    *(uint8_t*)0x7fff001fed29 = t560;
    *(uint64_t*)0x7fff001fed28 = v12052;

    // 0x1804bf806: cmp rax, 8
    *(bytes<0>*)<sym> = t561;

    // 0x1804bf80a: adc ecx, 0
    *(bytes<0>*)<sym> = t562;

    // 0x1804bf817: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t563;
    *(uint8_t*)0x7fff001fee26 = t564;
    *(uint8_t*)0x7fff001fee25 = t565;
    *(uint8_t*)0x7fff001fee24 = t566;
    *(uint8_t*)0x7fff001fee23 = t567;
    *(uint8_t*)0x7fff001fee22 = t568;
    *(uint8_t*)0x7fff001fee21 = t569;
    *(uint64_t*)0x7fff001fee20 = v12121;

    // 0x1804bf86c: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v12239;

    // 0x1804bf877: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12258;

    // 0x1804bf889: cmp edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x8;

    // 0x1804bf89a: cmp r12d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bf8ba: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v12355;

    // 0x1804bf8ce: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12387;

    // 0x1804bf8e2: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1804bf902: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1804bf90a: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bf92a: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bf936: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bf947: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12509;

    // 0x1804bf96e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12611;

    // 0x1804bf97d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12634;

    // 0x1804bf9a0: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x125bbec;

    // 0x1804bf9a9: test dword ptr [rbp - 0x48], 0x1ffffff
    *(bytes<0>*)<sym> = 0xda4414;

    // 0x1804bf9c8: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0xff25bbec;

    // 0x1804bf9de: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12773;

    // 0x1804bf9f4: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1804bf9fd: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12771;

    // 0x1804bfa09: cmp dword ptr [rbp - 0xc8], ebx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x1804bfa14: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1ffffff;

    // 0x1804bfa24: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1ffffff;

    // 0x1804bfa3a: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bfa58: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bfa6d: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bfa84: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x1;
    *(uint8_t*)0x7fff001fecd2 = 0x25;
    *(uint8_t*)0x7fff001fecd1 = 0xbb;
    *(uint64_t*)0x7fff001fecd0 = v13067;

    // 0x1804bfa94: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x1;
    *(uint8_t*)0x7fff001fed6a = 0x25;
    *(uint8_t*)0x7fff001fed69 = 0xbb;
    *(uint64_t*)0x7fff001fed68 = v13088;

    // 0x1804bfa9d: cmp dword ptr [rbp - 0xc0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bfaae: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13133;

    // 0x1804bfabd: cmp dword ptr [rbp - 8], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bfac3: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804bfadd: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13219;

    // 0x1804bfc3d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13639;

    // 0x1804bfc71: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v13711;

    // 0x1804bfc83: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13740;

    // 0x1804bfca8: cmp rsi, rax
    *(bytes<0>*)<sym> = v13770;

    // 0x1804bfd5c: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v13999;

    // 0x1804bfd71: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14022;

    // 0x1804bfd95: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7f690a9bbd8047d3;

    // 0x1804bfd9b: mov dword ptr [rbp - 0x48], ebx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1804bfde1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb38bdec98307274b;

    // 0x1804bfde7: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1804bfe23: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xabb68a9e8c7cce50;

    // 0x1804bfe30: mov dword ptr [rbp - 8], r8d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1804bfe3e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14270;

    // 0x1804bfe6e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xba;
    *(uint8_t*)0x7fff001fed66 = 0x70;
    *(uint8_t*)0x7fff001fed65 = 0x2c;
    *(uint8_t*)0x7fff001fed64 = 0x39;
    *(uint8_t*)0x7fff001fed63 = 0xde;
    *(uint8_t*)0x7fff001fed62 = 0xa8;
    *(uint8_t*)0x7fff001fed61 = 0x2;
    *(uint64_t*)0x7fff001fed60 = v14339;

    // 0x1804bfeda: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14475;

    // 0x1804bff5d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14630;

    // 0x1804bff72: cmp rbx, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x1804bff79: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t571;
    *(uint8_t*)0x7fff001fee2f = t571;

    // 0x1804bffba: mov qword ptr [rsi + rcx], r13
    *(uint64_t*)0x7fff001fed28 = v14716;

    // 0x1804bffd4: cmp r8, rcx
    *(bytes<0>*)<sym> = t572;

    // 0x1804bffdb: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = t573;

    // 0x1804c000d: mov ebx, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x1804c0025: cmp r8, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x1804c003b: mov r10d, esi
    *(bytes<0>*)<sym> = t576;

    // 0x1804c003e: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = t576;

    // 0x1804c0073: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t577;
    *(uint8_t*)0x7fff001fed7e = t578;
    *(uint8_t*)0x7fff001fed7d = t579;
    *(uint8_t*)0x7fff001fed7c = t580;
    *(uint8_t*)0x7fff001fed7b = t581;
    *(uint8_t*)0x7fff001fed7a = t582;
    *(uint8_t*)0x7fff001fed79 = t583;
    *(uint64_t*)0x7fff001fed78 = v14934;

    // 0x1804c00b8: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15024;

    // 0x1804c00bf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x3d;
    *(uint8_t*)0x7fff001fedd6 = 0x8a;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0xf0;
    *(uint8_t*)0x7fff001fedd3 = 0xc7;
    *(uint8_t*)0x7fff001fedd2 = 0x6c;
    *(uint8_t*)0x7fff001fedd1 = 0x39;
    *(uint64_t*)0x7fff001fedd0 = v15046;

    // 0x1804c00eb: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x1;
    *(uint8_t*)0x7fff001fedda = 0x25;
    *(uint8_t*)0x7fff001fedd9 = 0xbb;
    *(uint64_t*)0x7fff001fedd8 = v14869;

    // 0x1804c00fa: cmp edi, edx
    *(bytes<0>*)<sym> = 0x125bbec;

    // 0x1804c0101: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfeda4401;

    // 0x1804c012b: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c0176: cmp dword ptr [rbp - 0x98], edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1804c0182: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1804c01a9: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c01bd: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c022c: mov esi, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t584;

    // 0x1804c0251: cmp rsi, r8
    *(bytes<0>*)<sym> = t585;

    // 0x1804c0258: cmp r8, rdi
    *(bytes<0>*)<sym> = t586;

    // 0x1804c025b: sbb r9d, 0
    *(bytes<0>*)<sym> = t587;

    // 0x1804c02c3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t588;
    *(uint8_t*)0x7fff001fed56 = t589;
    *(uint8_t*)0x7fff001fed55 = t590;
    *(uint8_t*)0x7fff001fed54 = t591;
    *(uint8_t*)0x7fff001fed53 = t592;
    *(uint8_t*)0x7fff001fed52 = t593;
    *(uint8_t*)0x7fff001fed51 = t594;
    *(uint64_t*)0x7fff001fed50 = v15906;

    // 0x1804c02ff: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1804c031c: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x1804c0330: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16036;

    // 0x1804c0342: cmp edi, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1804c034b: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c0378: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16166;

    // 0x1804c037f: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v15927;

    // 0x1804c0394: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v16206;

    // 0x1804c03a4: cmp r13d, edi
    *(bytes<0>*)<sym> = 0xffd00000;

    // 0x1804c03af: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x1804c03bf: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c03d6: mov qword ptr [rdi + rsi], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x1;
    *(uint8_t*)0x7fff001fed2a = 0x25;
    *(uint8_t*)0x7fff001fed29 = 0xbb;
    *(uint64_t*)0x7fff001fed28 = v16312;

    // 0x1804c03e1: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c04b4: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xffffff88;

    // 0x1804c04da: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c04e1: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c050f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v16786;

    // 0x1804c0575: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v16938;

    // 0x1804c0591: cmp r15d, 0x27
    *(bytes<0>*)<sym> = 0x125bbec;

    // 0x1804c05ae: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c0647: cmp dword ptr [rbp - 0x90], esi
    *(bytes<0>*)<sym> = 0xfedfd458;

    // 0x1804c0652: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c0684: cmp dword ptr [rbp - 0x10c], esi
    *(bytes<0>*)<sym> = 0xffa66ae0;

    // 0x1804c0692: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x599520;

    // 0x1804c06a4: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c06b2: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = 0x3d;
    *(uint8_t*)0x7fff001fee46 = 0x8a;
    *(uint8_t*)0x7fff001fee45 = 0x42;
    *(uint8_t*)0x7fff001fee44 = 0xf0;
    *(uint8_t*)0x7fff001fee43 = 0xc7;
    *(uint8_t*)0x7fff001fee42 = 0x6c;
    *(uint8_t*)0x7fff001fee41 = 0x39;
    *(uint64_t*)0x7fff001fee40 = v17404;

    // 0x1804c06bc: mov qword ptr [rdi + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t595;
    *(uint8_t*)0x7fff001fee7e = t596;
    *(uint8_t*)0x7fff001fee7d = t597;
    *(uint8_t*)0x7fff001fee7c = t598;
    *(uint8_t*)0x7fff001fee7b = t599;
    *(uint8_t*)0x7fff001fee7a = t600;
    *(uint8_t*)0x7fff001fee79 = t601;
    *(uint64_t*)0x7fff001fee78 = v17417;

    // 0x1804c06c7: mov qword ptr [rdi + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v17430;

    // 0x1804c06d6: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c0758: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x59;
    *(uint8_t*)0x7fff001fed3e = 0x70;
    *(uint8_t*)0x7fff001fed3d = 0xb3;
    *(uint8_t*)0x7fff001fed3c = 0x2a;
    *(uint8_t*)0x7fff001fed3b = 0x41;
    *(uint8_t*)0x7fff001fed3a = 0x20;
    *(uint8_t*)0x7fff001fed39 = 0x2b;
    *(uint64_t*)0x7fff001fed38 = v17631;

    // 0x1804c07f3: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x59;
    *(uint8_t*)0x7fff001feec6 = 0x70;
    *(uint8_t*)0x7fff001feec5 = 0xb3;
    *(uint8_t*)0x7fff001feec4 = 0x2a;
    *(uint8_t*)0x7fff001feec3 = 0x41;
    *(uint8_t*)0x7fff001feec2 = 0x20;
    *(uint8_t*)0x7fff001feec1 = 0x2b;
    *(uint64_t*)0x7fff001feec0 = v17836;

    // 0x1804c08b3: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v18131;

    // 0x1804c08c2: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x59;
    *(uint8_t*)0x7fff001fef36 = 0x70;
    *(uint8_t*)0x7fff001fef35 = 0xb3;
    *(uint8_t*)0x7fff001fef34 = 0x2a;
    *(uint8_t*)0x7fff001fef33 = 0x41;
    *(uint8_t*)0x7fff001fef32 = 0x20;
    *(uint8_t*)0x7fff001fef31 = 0x2b;
    *(uint64_t*)0x7fff001fef30 = v18150;

    // 0x1804c08ed: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v18187;

    // 0x1804c0911: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t602;
    *(uint8_t*)0x7fff001fef66 = t603;
    *(uint8_t*)0x7fff001fef65 = t604;
    *(uint8_t*)0x7fff001fef64 = t605;
    *(uint8_t*)0x7fff001fef63 = t606;
    *(uint8_t*)0x7fff001fef62 = t607;
    *(uint8_t*)0x7fff001fef61 = t608;
    *(uint64_t*)0x7fff001fef60 = v18227;

    // 0x1804c094b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18298;

    // 0x1804c0953: mov ecx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t576;

    // 0x1804c0968: mov esi, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x1804c0978: mov esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t573;

    // 0x1804c09ff: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v18515;

    // 0x1804c0a07: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v18496;

    // 0x1804c0a56: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v18601;

    // 0x1803a607f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x1803a6084;

    // 0x1803a608c: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x1803a6091;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v18848;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v18852;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v18872;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v18862;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t610;
    *(uint8_t*)0x7fff001fefd6 = t611;
    *(uint8_t*)0x7fff001fefd5 = t612;
    *(uint8_t*)0x7fff001fefd4 = t613;
    *(uint8_t*)0x7fff001fefd3 = t614;
    *(uint8_t*)0x7fff001fefd2 = t615;
    *(uint8_t*)0x7fff001fefd1 = t616;
    *(uint64_t*)0x7fff001fefd0 = v18868;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t617;
    *(uint8_t*)0x7fff001fefce = t618;
    *(uint8_t*)0x7fff001fefcd = t619;
    *(uint8_t*)0x7fff001fefcc = t620;
    *(uint8_t*)0x7fff001fefcb = t621;
    *(uint8_t*)0x7fff001fefca = t622;
    *(uint8_t*)0x7fff001fefc9 = t623;
    *(uint64_t*)0x7fff001fefc8 = v18826;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = 0x59;
    *(uint8_t*)0x7fff001fefc6 = 0x70;
    *(uint8_t*)0x7fff001fefc5 = 0xb3;
    *(uint8_t*)0x7fff001fefc4 = 0x2a;
    *(uint8_t*)0x7fff001fefc3 = 0x41;
    *(uint8_t*)0x7fff001fefc2 = 0x20;
    *(uint8_t*)0x7fff001fefc1 = 0x2b;
    *(uint64_t*)0x7fff001fefc0 = v18860;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x8a0e206b2d223425: add byte ptr [rax], al
    *(uint8_t*)0x8a0e206b2d222d35 = 0xd;
```
