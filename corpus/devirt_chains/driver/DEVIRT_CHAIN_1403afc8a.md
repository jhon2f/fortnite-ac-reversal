# Devirtualized pseudocode — chain driver_1403afc8a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403afc8a` |
| seed | `0x3f28e2f13772eaed` |
| insns_emulated | `4000` |
| expected_insns | `955` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d1e1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 913 |
| raw mem_writes | 7006 |
| stmts after lifting | 7919 |
| constant-only writes before fold | 7162 |
| constant-only writes after fold  | 7162 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 6562 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.23 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d1e3
```

## CSE common sub-expressions

```
    t1 = (v4177 ^ v4173)
    t2 = (v4179 * v4173)
    t3 = (v4190 >> 0x3c)
    t4 = (v4199 >> 0x20)
    t5 = (v4201 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
    t6 = (v4217 ^ v4215)
    t7 = (v4221 * v4215)
    t8 = (v4232 >> 0x3c)
    t9 = (v4241 >> 0x20)
   t10 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t11 = (v4208 ^ v4186)
   t12 = (v4257 * v4173)
   t13 = (v4250 ^ v4228)
   t14 = (v4268 * v4215)
   t15 = (v4275 ^ v4264)
   t16 = (v4286 + v4279)
   t17 = (v4298 ^ v4296)
   t18 = (v4300 * v4296)
   t19 = (v4311 >> 0x3c)
   t20 = (v4320 >> 0x20)
   t21 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t22 = (v4329 ^ v4307)
   t23 = (v4336 * v4296)
   t24 = (v4343 ^ v4264)
   t25 = (v4354 ^ v4347)
   t26 = (v4365 ^ v4363)
   t27 = (v4367 * v4363)
   t28 = (v4378 >> 0x3c)
   t29 = (v4387 >> 0x20)
   t30 = (v4389 >> (zext<64>(extract<7:0>(v4380)) & 0x3f))
   t31 = (v4396 ^ v4374)
   t32 = (v4403 * v4363)
   t33 = (v4410 ^ v4264)
   t34 = (v4421 ^ v4414)
   t35 = (v4423 | v4356)
   t36 = concat(0x0, ((v4442 == 1) ? 0x1 : 0x0))
   t37 = (v4448 ^ v4446)
   t38 = (v4450 * v4446)
   t39 = (v4461 >> 0x3c)
   t40 = (v4470 >> 0x20)
   t41 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t42 = (v4479 ^ v4457)
   t43 = (v4486 * v4446)
   t44 = (v4493 ^ v4264)
   t45 = concat(0x0, ((v4519 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4523)
   t47 = (v4524 * v4288)
   t48 = (v4628 - v4531)
   t49 = (v4593 - v4642)
   t50 = (v4660 ^ v4658)
   t51 = (v4662 * v4658)
   t52 = (v4673 >> 0x3c)
   t53 = (v4682 >> 0x20)
   t54 = (v4684 >> (zext<64>(extract<7:0>(v4675)) & 0x3f))
   t55 = (v4698 + v4650)
   t56 = (v4691 ^ v4669)
   t57 = (v4708 * v4658)
   t58 = (v4721 ^ v4719)
   t59 = (v4723 * v4719)
   t60 = (v4734 >> 0x3c)
   t61 = (v4743 >> 0x20)
   t62 = (v4745 >> (zext<64>(extract<7:0>(v4736)) & 0x3f))
   t63 = (v4752 ^ v4730)
   t64 = (v4759 * v4719)
   t65 = (v4766 ^ v4715)
   t66 = (v4777 ^ v4770)
   t67 = (v4801 ^ v4799)
   t68 = (v4803 * v4799)
   t69 = (v4814 >> 0x3c)
   t70 = (v4823 >> 0x20)
   t71 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
   t72 = (v4832 ^ v4810)
   t73 = (v4839 * v4799)
   t74 = (v4846 ^ v4715)
   t75 = (v4857 ^ v4850)
   t76 = (v4923 | v4859)
   t77 = concat(extract<63:8>(v4859), ((v4930 == 1) ? 0x1 : 0x0))
   t78 = (v4936 ^ v4934)
   t79 = (v4938 * v4934)
   t80 = (v4949 >> 0x3c)
   t81 = (v4958 >> 0x20)
   t82 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t83 = (v4967 ^ v4945)
   t84 = (v4974 * v4934)
   t85 = (v4981 ^ v4715)
   t86 = (v4999 ^ v4992)
   t87 = concat(0x0, ((v5006 == 1) ? 0x1 : 0x0))
   t88 = (v2988 ^ v5032)
   t89 = (v5034 * v5032)
   t90 = (v5045 >> 0x3c)
   t91 = (v5054 >> 0x20)
   t92 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
   t93 = (v5063 ^ v5041)
   t94 = (v5070 * v5032)
   t95 = (v5077 ^ v4715)
   t96 = (v5081 - v5088)
   t97 = (v5146 + v5096)
   t98 = (v5318 - v5316)
   t99 = (v5518 - v5088)
  t100 = (v5544 + v5536)
  t101 = (v5316 + v2792)
  t102 = (v5570 + v5562)
  t103 = (v5618 - v5620)
  t104 = (v5636 - v5620)
  t105 = (v5732 - v5634)
  t106 = (v5001 | v4859)
  t107 = (v5784 | v4779)
  t108 = concat(0x0, ((v5803 == 0) ? 0x1 : 0x0))
  t109 = concat(0x0, (((v5803 == 0) ? 0x1 : 0x0) | 0x1))
  t110 = concat(0x0, ((((v5803 == 0) ? 0x1 : 0x0) | 0x1) & 0x51))
  t111 = zext<?>(v5824)
  t112 = zext<?>(v5827)
  t113 = (v5875 * v5734)
  t114 = (v5882 + v5742)
  t115 = (v6668 - v6675)
  t116 = (v6685 + v6677)
  t117 = (v6712 - v6716)
  t118 = (v6726 + v6718)
  t119 = (v6697 - v6716)
  t120 = (v6756 + v6748)
  t121 = (v6675 * v6708)
  t122 = zext<?>(v6856)
  t123 = zext<?>(v6859)
  t124 = zext<?>(v6867)
  t125 = zext<?>(v6878)
  t126 = zext<?>(v6881)
  t127 = zext<?>(v6889)
  t128 = zext<?>(v6898)
  t129 = zext<?>(v6907)
  t130 = zext<?>(v6916)
  t131 = (v6924 >> 0x1f)
  t132 = (v6933 >> 0x1e)
  t133 = zext<?>(v6942)
  t134 = concat(0x0, ((v6959 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v7001)
  t137 = zext<?>(v7012)
  t138 = zext<?>(v7017)
  t139 = zext<?>(v7025)
  t140 = zext<?>(v7034)
  t141 = zext<?>(v7043)
  t142 = (v7035 << 0x1f)
  t143 = (v6917 | v7051)
  t144 = (v7065 >> 0x3e)
  t145 = (v6854 >> 0x3d)
  t146 = concat(extract<63:8>(v7074), (extract<7:0>(v7074) & 0x2))
  t147 = concat(extract<63:8>(v6882), ((v7090 == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v7002), ((v7103 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((v6959 == 1) ? 0x1 : 0x0) & ((v7103 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((v6959 == 1) ? 0x1 : 0x0) & ((v7103 == 1) ? 0x1 : 0x0)) | ((v7090 == 1) ? 0x1 : 0x0)))
  t151 = concat(0x7fff001fee, (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v7209)
  t153 = zext<?>(v7218)
  t154 = concat(extract<63:8>(v6882), ((v7232 == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, ((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7232 == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, (((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7232 == 1) ? 0x1 : 0x0)) | (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0)))
  t157 = concat(0x0, ((((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7232 == 1) ? 0x1 : 0x0)) | (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7074) & 0x2)))
  t158 = concat(0x0, (((((v6959 == 1) ? 0x1 : 0x0) & ((v7103 == 1) ? 0x1 : 0x0)) | ((v7090 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7067)))
  t159 = concat(0x0, ~(((((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7232 == 1) ? 0x1 : 0x0)) | (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7074) & 0x2))))
  t160 = concat(0x0, (~(((((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7232 == 1) ? 0x1 : 0x0)) | (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7074) & 0x2))) + (((((v6959 == 1) ? 0x1 : 0x0) & ((v7103 == 1) ? 0x1 : 0x0)) | ((v7090 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7067))))
  t161 = (v7058 & v7275)
  t162 = zext<?>(v7285)
  t163 = (v7286 << 0x3e)
  t164 = (v7277 | v7288)
  t165 = (v7338 - v7295)
  t166 = (v7348 + v7295)
  t167 = (v7572 + v7131)
  t168 = extract<63:56>(v2048)
  t169 = extract<55:48>(v2048)
  t170 = extract<47:40>(v2048)
  t171 = extract<39:32>(v2048)
  t172 = extract<31:24>(v2048)
  t173 = extract<23:16>(v2048)
  t174 = extract<15:8>(v2048)
  t175 = extract<63:56>(v2050)
  t176 = extract<55:48>(v2050)
  t177 = extract<47:40>(v2050)
  t178 = extract<39:32>(v2050)
  t179 = extract<31:24>(v2050)
  t180 = extract<23:16>(v2050)
  t181 = extract<15:8>(v2050)
  t182 = extract<63:56>(v2054)
  t183 = extract<55:48>(v2054)
  t184 = extract<47:40>(v2054)
  t185 = extract<39:32>(v2054)
  t186 = extract<31:24>(v2054)
  t187 = extract<23:16>(v2054)
  t188 = extract<15:8>(v2054)
  t189 = extract<63:56>(v2058)
  t190 = extract<55:48>(v2058)
  t191 = extract<47:40>(v2058)
  t192 = extract<39:32>(v2058)
  t193 = extract<31:24>(v2058)
  t194 = extract<23:16>(v2058)
  t195 = extract<15:8>(v2058)
  t196 = extract<63:56>(v2056)
  t197 = extract<55:48>(v2056)
  t198 = extract<47:40>(v2056)
  t199 = extract<39:32>(v2056)
  t200 = extract<31:24>(v2056)
  t201 = extract<23:16>(v2056)
  t202 = extract<15:8>(v2056)
  t203 = extract<63:56>(v2051)
  t204 = extract<55:48>(v2051)
  t205 = extract<47:40>(v2051)
  t206 = extract<39:32>(v2051)
  t207 = extract<31:24>(v2051)
  t208 = extract<23:16>(v2051)
  t209 = extract<15:8>(v2051)
  t210 = extract<63:56>(v2053)
  t211 = extract<55:48>(v2053)
  t212 = extract<47:40>(v2053)
  t213 = extract<39:32>(v2053)
  t214 = extract<31:24>(v2053)
  t215 = extract<23:16>(v2053)
  t216 = extract<15:8>(v2053)
  t217 = extract<63:56>(v2055)
  t218 = extract<55:48>(v2055)
  t219 = extract<47:40>(v2055)
  t220 = extract<39:32>(v2055)
  t221 = extract<31:24>(v2055)
  t222 = extract<23:16>(v2055)
  t223 = extract<15:8>(v2055)
  t224 = extract<63:56>(v2057)
  t225 = extract<55:48>(v2057)
  t226 = extract<47:40>(v2057)
  t227 = extract<39:32>(v2057)
  t228 = extract<31:24>(v2057)
  t229 = extract<23:16>(v2057)
  t230 = extract<15:8>(v2057)
  t231 = extract<63:56>(v2403)
  t232 = extract<55:48>(v2403)
  t233 = extract<47:40>(v2403)
  t234 = extract<39:32>(v2403)
  t235 = extract<31:24>(v2403)
  t236 = extract<23:16>(v2403)
  t237 = extract<15:8>(v2403)
  t238 = extract<63:56>(v2059)
  t239 = extract<55:48>(v2059)
  t240 = extract<47:40>(v2059)
  t241 = extract<39:32>(v2059)
  t242 = extract<31:24>(v2059)
  t243 = extract<23:16>(v2059)
  t244 = extract<15:8>(v2059)
  t245 = extract<63:56>(v2049)
  t246 = extract<55:48>(v2049)
  t247 = extract<47:40>(v2049)
  t248 = extract<39:32>(v2049)
  t249 = extract<31:24>(v2049)
  t250 = extract<23:16>(v2049)
  t251 = extract<15:8>(v2049)
  t252 = extract<63:56>(v2805)
  t253 = extract<55:48>(v2805)
  t254 = extract<47:40>(v2805)
  t255 = extract<39:32>(v2805)
  t256 = extract<31:24>(v2805)
  t257 = extract<23:16>(v2805)
  t258 = extract<15:8>(v2805)
  t259 = extract<63:56>(v2973)
  t260 = extract<55:48>(v2973)
  t261 = extract<47:40>(v2973)
  t262 = extract<39:32>(v2973)
  t263 = extract<31:24>(v2973)
  t264 = extract<23:16>(v2973)
  t265 = extract<15:8>(v2973)
  t266 = extract<63:56>(v3003)
  t267 = extract<55:48>(v3003)
  t268 = extract<47:40>(v3003)
  t269 = extract<39:32>(v3003)
  t270 = extract<31:24>(v3003)
  t271 = extract<23:16>(v3003)
  t272 = extract<15:8>(v3003)
  t273 = extract<63:56>(v3016)
  t274 = extract<55:48>(v3016)
  t275 = extract<47:40>(v3016)
  t276 = extract<39:32>(v3016)
  t277 = extract<31:24>(v3016)
  t278 = extract<23:16>(v3016)
  t279 = extract<15:8>(v3016)
  t280 = (v4497 - v4504)
  t281 = (extract<31:0>(v4521) & extract<31:0>(v4444))
  t282 = extract<63:56>(v4779)
  t283 = extract<55:48>(v4779)
  t284 = extract<47:40>(v4779)
  t285 = extract<39:32>(v4779)
  t286 = extract<31:24>(v4779)
  t287 = extract<23:16>(v4779)
  t288 = extract<15:8>(v4779)
  t289 = extract<63:56>(v4859)
  t290 = extract<55:48>(v4859)
  t291 = extract<47:40>(v4859)
  t292 = extract<39:32>(v4859)
  t293 = extract<31:24>(v4859)
  t294 = extract<23:16>(v4859)
  t295 = extract<15:8>(v4859)
  t296 = extract<63:56>(v5597)
  t297 = extract<55:48>(v5597)
  t298 = extract<47:40>(v5597)
  t299 = extract<39:32>(v5597)
  t300 = extract<31:24>(v5597)
  t301 = extract<23:16>(v5597)
  t302 = extract<15:8>(v5597)
  t303 = extract<63:56>(v5704)
  t304 = extract<55:48>(v5704)
  t305 = extract<47:40>(v5704)
  t306 = extract<39:32>(v5704)
  t307 = extract<31:24>(v5704)
  t308 = extract<23:16>(v5704)
  t309 = extract<15:8>(v5704)
  t310 = ((((v5803 == 0) ? 0x1 : 0x0) | 0x1) & 0x51)
  t311 = zext<?>(v5823)
  t312 = (v5824 & 0x1)
  t313 = extract<63:56>(v5974)
  t314 = extract<55:48>(v5974)
  t315 = extract<47:40>(v5974)
  t316 = extract<39:32>(v5974)
  t317 = extract<31:24>(v5974)
  t318 = extract<23:16>(v5974)
  t319 = extract<15:8>(v5974)
  t320 = extract<31:0>(v6854)
  t321 = (v6856 & 0x32a02524)
  t322 = (v6859 + v6859)
  t323 = extract<31:0>((v6854 + v6876))
  t324 = (v6878 & 0x7fffffff)
  t325 = -(v6867)
  t326 = (v6889 + extract<31:0>(v6854))
  t327 = (v6898 + 0x72a02524)
  t328 = (v6907 & 0x7fffffff)
  t329 = (extract<31:0>(v6935) & 0x3a7dcda3)
  t330 = (v6881 - 0x72a02524)
  t331 = (v6916 - v6881)
  t332 = (extract<31:0>(v6926) + extract<31:0>(v6965))
  t333 = extract<31:0>((v7002 + v7010))
  t334 = (v7012 & 0x7fffffff)
  t335 = (v7012 - v6942)
  t336 = (v7025 - extract<31:0>(v6982))
  t337 = (0x7fffffff & v7034)
  t338 = (v7017 - 0x1d3ee6d1)
  t339 = (v7001 & 0x7fffffff)
  t340 = (v7043 - v7017)
  t341 = extract<63:56>(v7131)
  t342 = extract<55:48>(v7131)
  t343 = extract<47:40>(v7131)
  t344 = extract<39:32>(v7131)
  t345 = extract<31:24>(v7131)
  t346 = extract<23:16>(v7131)
  t347 = extract<15:8>(v7131)
  t348 = extract<63:56>(v7144)
  t349 = extract<55:48>(v7144)
  t350 = extract<47:40>(v7144)
  t351 = extract<39:32>(v7144)
  t352 = extract<31:24>(v7144)
  t353 = extract<23:16>(v7144)
  t354 = extract<15:8>(v7144)
  t355 = extract<63:56>(v7157)
  t356 = extract<55:48>(v7157)
  t357 = extract<47:40>(v7157)
  t358 = extract<39:32>(v7157)
  t359 = extract<31:24>(v7157)
  t360 = extract<23:16>(v7157)
  t361 = extract<15:8>(v7157)
  t362 = extract<63:56>(v6846)
  t363 = extract<55:48>(v6846)
  t364 = extract<47:40>(v6846)
  t365 = extract<39:32>(v6846)
  t366 = extract<31:24>(v6846)
  t367 = extract<23:16>(v6846)
  t368 = extract<15:8>(v6846)
  t369 = (v6942 + extract<31:0>(v6982))
  t370 = -(v7209)
  t371 = (v7218 & 0x7fffffff)
  t372 = (~(((((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7232 == 1) ? 0x1 : 0x0)) | (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7074) & 0x2))) + (((((v6959 == 1) ? 0x1 : 0x0) & ((v7103 == 1) ? 0x1 : 0x0)) | ((v7090 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7067)))
  t373 = zext<?>(v7284)
  t374 = extract<63:56>(v7352)
  t375 = extract<55:48>(v7352)
  t376 = extract<47:40>(v7352)
  t377 = extract<39:32>(v7352)
  t378 = extract<31:24>(v7352)
  t379 = extract<23:16>(v7352)
  t380 = extract<15:8>(v7352)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422b89f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142036b4a: mov rbp, rsp
    rbp = v2770;

    // 0x142036b54: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142036b5c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142036b65: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142036b6d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142036b89: mov rdx, rax
    rdx = v2831;

    // 0x142036b8f: mov rcx, rdx
    rcx = v2835;

    // 0x142036bb6: mov r10, r8
    r10 = v2880;

    // 0x142036be9: mov rcx, r8
    rcx = v2931;

    // 0x142036bec: or rcx, r10
    rcx = v2944;

    // 0x142036bef: imul rdi, rcx
    rdi = v2855;

    // 0x142036bf9: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x142036c05: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x142036c0d: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x142036c15: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142036c21: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x142036c2d: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142036c57: mov rdi, rdx
    rdi = v2835;

    // 0x142036c6a: imul r9, rcx
    r9 = v3063;

    // 0x142036cc9: imul rdi, rcx
    rdi = v3123;

    // 0x142036ce8: mov rsi, rax
    rsi = v3203;

    // 0x142036cfb: imul rdi, rcx
    rdi = v3223;

    // 0x142036d30: imul rsi, rcx
    rsi = v3283;

    // 0x142036d37: mov r11, r10
    r11 = v2986;

    // 0x142036d4e: mov rcx, qword ptr [rax + rdx]
    rcx = v3141;

    // 0x142036d5c: mov rdx, rcx
    rdx = v3326;

    // 0x142036d5f: mov r10, rcx
    r10 = v3326;

    // 0x142036d69: mov rcx, rdx
    rcx = v3341;

    // 0x142036d70: mov r9, rdx
    r9 = v3341;

    // 0x142036d87: mov rdi, r10
    rdi = v3332;

    // 0x142036d91: mov rcx, rdi
    rcx = v3388;

    // 0x142036d98: mov rdx, rdi
    rdx = v3388;

    // 0x142036dba: mov rsi, r10
    rsi = v3332;

    // 0x142036dbd: mov r12, r10
    r12 = v3332;

    // 0x142036dc7: mov rcx, rsi
    rcx = v3452;

    // 0x142036dce: mov rdi, rsi
    rdi = v3452;

    // 0x142036de5: mov r10, rcx
    r10 = v3483;

    // 0x142036e34: mov rdi, r12
    rdi = v3443;

    // 0x142036e45: mov rcx, rdi
    rcx = v3606;

    // 0x142036e4c: mov r10, rdi
    r10 = v3606;

    // 0x142036e7f: mov r14, rcx
    r14 = v3677;

    // 0x142036ea6: mov rdx, r11
    rdx = v3303;

    // 0x142036ebd: sub rdx, rcx
    rdx = v3761;

    // 0x142036ed0: add rsi, rcx
    rsi = v3787;

    // 0x142036ed3: mov r10, qword ptr [rbp - 0x10]
    r10 = v2880;

    // 0x142036edb: add rsi, rax
    rsi = v3795;

    // 0x142036ee5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2990;

    // 0x142036ee9: mov rcx, rdi
    rcx = v3828;

    // 0x142036efa: mov rax, rcx
    rax = v3832;

    // 0x142036f00: mov rsi, rax
    rsi = v3843;

    // 0x142036f26: add rax, rsi
    rax = v3848;

    // 0x142036f35: mov rdi, rax
    rdi = v3883;

    // 0x142036f3b: add rdi, rdi
    rdi = v3903;

    // 0x142036f3e: lea rcx, [rax + rbx]
    rcx = v3899;

    // 0x142036f42: mov rsi, rcx
    rsi = v3918;

    // 0x142036f45: sub rcx, rdi
    rcx = v3918;

    // 0x142036f48: mov rdi, rax
    rdi = v3883;

    // 0x142036fb1: mov rbx, r13
    rbx = v2912;

    // 0x142036fc1: mov rsi, rdx
    rsi = v4046;

    // 0x142036fce: sub rax, rcx
    rax = v4116;

    // 0x142036fde: add rcx, rsi
    rcx = v4103;

    // 0x142036fe5: add rdx, rcx
    rdx = v4142;

    // 0x142036ff9: mov r11, qword ptr [rbp - 0x50]
    r11 = v3003;

    // 0x142036ffd: mov rsi, r11
    rsi = v4175;

    // 0x142037000: xor rsi, rdx
    rsi = t1;

    // 0x142037003: imul rsi, rdx
    rsi = t2;

    // 0x142037007: mov rcx, rsi
    rcx = v4186;

    // 0x14203700a: shr rcx, 0x3c
    rcx = t3;

    // 0x14203700e: mov rax, rsi
    rax = v4186;

    // 0x142037011: shr rax, 0x20
    rax = t4;

    // 0x142037015: shr rax, cl
    rax = t5;

    // 0x142037022: mov r10, r11
    r10 = v4175;

    // 0x142037025: mov r13, r11
    r13 = v4175;

    // 0x142037028: xor r10, rdi
    r10 = t6;

    // 0x14203702b: imul r10, rdi
    r10 = t7;

    // 0x14203702f: mov rcx, r10
    rcx = v4228;

    // 0x142037032: shr rcx, 0x3c
    rcx = t8;

    // 0x142037036: mov r11, r10
    r11 = v4228;

    // 0x142037039: shr r11, 0x20
    r11 = t9;

    // 0x14203703d: shr r11, cl
    r11 = t10;

    // 0x142037040: xor rax, rsi
    rax = t11;

    // 0x142037043: imul rax, rdx
    rax = t12;

    // 0x142037047: xor r11, r10
    r11 = t13;

    // 0x14203704a: imul r11, rdi
    r11 = t14;

    // 0x14203704e: xor r11, rax
    r11 = t15;

    // 0x14203705b: add rdx, r11
    rdx = t16;

    // 0x142037068: mov rdi, r13
    rdi = v4219;

    // 0x14203706b: xor rdi, rsi
    rdi = t17;

    // 0x14203706e: imul rdi, rsi
    rdi = t18;

    // 0x142037072: mov rcx, rdi
    rcx = v4307;

    // 0x142037075: shr rcx, 0x3c
    rcx = t19;

    // 0x142037079: mov r10, rdi
    r10 = v4307;

    // 0x14203707c: shr r10, 0x20
    r10 = t20;

    // 0x142037080: shr r10, cl
    r10 = t21;

    // 0x142037083: xor r10, rdi
    r10 = t22;

    // 0x142037086: imul r10, rsi
    r10 = t23;

    // 0x14203708a: xor r10, rax
    r10 = t24;

    // 0x142037097: xor rdi, r10
    rdi = t25;

    // 0x1420370a4: mov r10, r13
    r10 = v4219;

    // 0x1420370a7: xor r10, rsi
    r10 = t26;

    // 0x1420370aa: imul r10, rsi
    r10 = t27;

    // 0x1420370ae: mov rcx, r10
    rcx = v4374;

    // 0x1420370b1: shr rcx, 0x3c
    rcx = t28;

    // 0x1420370b5: mov r11, r10
    r11 = v4374;

    // 0x1420370b8: shr r11, 0x20
    r11 = t29;

    // 0x1420370bc: shr r11, cl
    r11 = t30;

    // 0x1420370bf: xor r11, r10
    r11 = t31;

    // 0x1420370c2: imul r11, rsi
    r11 = t32;

    // 0x1420370c6: xor r11, rax
    r11 = t33;

    // 0x1420370d3: xor rcx, r11
    rcx = t34;

    // 0x1420370d8: or rcx, rdi
    rcx = t35;

    // 0x1420370db: sete sil
    rsi = t36;

    // 0x1420370e9: mov r10, r13
    r10 = v4219;

    // 0x1420370ec: xor r10, rdi
    r10 = t37;

    // 0x1420370ef: imul r10, rdi
    r10 = t38;

    // 0x1420370f3: mov rcx, r10
    rcx = v4457;

    // 0x1420370f6: shr rcx, 0x3c
    rcx = t39;

    // 0x1420370fa: mov r11, r10
    r11 = v4457;

    // 0x1420370fd: shr r11, 0x20
    r11 = t40;

    // 0x142037101: shr r11, cl
    r11 = t41;

    // 0x142037104: xor r11, r10
    r11 = t42;

    // 0x142037107: imul r11, rdi
    r11 = t43;

    // 0x14203710b: xor r11, rax
    r11 = t44;

    // 0x14203711d: sete al
    rax = t45;

    // 0x142037120: and eax, esi
    rax = t46;

    // 0x142037122: imul rax, rdx
    rax = t47;

    // 0x142037130: mov rsi, r12
    rsi = v3443;

    // 0x14203713a: mov rcx, rsi
    rcx = v4546;

    // 0x142037141: mov rdi, rsi
    rdi = v4546;

    // 0x142037155: mov rsi, rdi
    rsi = v4586;

    // 0x14203715f: mov r13, r15
    r13 = v2820;

    // 0x142037175: sub r9, rax
    r9 = t48;

    // 0x14203717c: add r9, rax
    r9 = v4531;

    // 0x14203717f: sub rsi, r9
    rsi = t49;

    // 0x14203718c: mov r10, r8
    r10 = v2988;

    // 0x14203718f: xor r10, rdi
    r10 = t50;

    // 0x142037192: imul r10, rdi
    r10 = t51;

    // 0x142037196: mov rcx, r10
    rcx = v4669;

    // 0x142037199: shr rcx, 0x3c
    rcx = t52;

    // 0x14203719d: mov rdx, r10
    rdx = v4669;

    // 0x1420371a0: shr rdx, 0x20
    rdx = t53;

    // 0x1420371a4: shr rdx, cl
    rdx = t54;

    // 0x1420371b1: add r15, rsi
    r15 = t55;

    // 0x1420371b4: xor rdx, r10
    rdx = t56;

    // 0x1420371b7: imul rdx, rdi
    rdx = t57;

    // 0x1420371c5: mov rdi, r8
    rdi = v2988;

    // 0x1420371c8: xor rdi, rsi
    rdi = t58;

    // 0x1420371cb: imul rdi, rsi
    rdi = t59;

    // 0x1420371cf: mov rcx, rdi
    rcx = v4730;

    // 0x1420371d2: shr rcx, 0x3c
    rcx = t60;

    // 0x1420371d6: mov r10, rdi
    r10 = v4730;

    // 0x1420371d9: shr r10, 0x20
    r10 = t61;

    // 0x1420371dd: shr r10, cl
    r10 = t62;

    // 0x1420371e0: xor r10, rdi
    r10 = t63;

    // 0x1420371e3: imul r10, rsi
    r10 = t64;

    // 0x1420371e7: xor r10, rdx
    r10 = t65;

    // 0x1420371f4: xor rax, r10
    rax = t66;

    // 0x1420371f7: mov r12, rax
    r12 = v4779;

    // 0x14203720b: mov rdi, r8
    rdi = v2988;

    // 0x14203720e: xor rdi, rsi
    rdi = t67;

    // 0x142037211: imul rdi, rsi
    rdi = t68;

    // 0x142037215: mov rcx, rdi
    rcx = v4810;

    // 0x142037218: shr rcx, 0x3c
    rcx = t69;

    // 0x14203721c: mov r10, rdi
    r10 = v4810;

    // 0x14203721f: shr r10, 0x20
    r10 = t70;

    // 0x142037223: shr r10, cl
    r10 = t71;

    // 0x142037226: xor r10, rdi
    r10 = t72;

    // 0x142037229: imul r10, rsi
    r10 = t73;

    // 0x14203722d: xor r10, rdx
    r10 = t74;

    // 0x14203723a: xor rsi, r10
    rsi = t75;

    // 0x14203725b: mov rcx, r12
    rcx = v4786;

    // 0x14203725e: or rcx, rsi
    rcx = t76;

    // 0x142037261: sete sil
    rsi = t77;

    // 0x14203726f: mov r11, r8
    r11 = v2988;

    // 0x142037272: xor r11, r10
    r11 = t78;

    // 0x142037275: imul r11, r10
    r11 = t79;

    // 0x142037279: mov rcx, r11
    rcx = v4945;

    // 0x14203727c: shr rcx, 0x3c
    rcx = t80;

    // 0x142037280: mov r14, r11
    r14 = v4945;

    // 0x142037283: shr r14, 0x20
    r14 = t81;

    // 0x142037287: shr r14, cl
    r14 = t82;

    // 0x14203728a: xor r14, r11
    r14 = t83;

    // 0x14203728d: imul r14, r10
    r14 = t84;

    // 0x142037294: xor r14, rdx
    r14 = t85;

    // 0x1420372a1: xor r12, r14
    r12 = t86;

    // 0x1420372a9: sete al
    rax = t87;

    // 0x1420372bf: xor r8, r11
    r8 = t88;

    // 0x1420372c2: imul r8, r11
    r8 = t89;

    // 0x1420372c6: mov rcx, r8
    rcx = v5041;

    // 0x1420372c9: shr rcx, 0x3c
    rcx = t90;

    // 0x1420372cd: mov r10, r8
    r10 = v5041;

    // 0x1420372d0: shr r10, 0x20
    r10 = t91;

    // 0x1420372d4: shr r10, cl
    r10 = t92;

    // 0x1420372d7: xor r10, r8
    r10 = t93;

    // 0x1420372da: imul r10, r11
    r10 = t94;

    // 0x1420372de: xor r10, rdx
    r10 = t95;

    // 0x1420372e1: add r15, r9
    r15 = v4642;

    // 0x1420372e4: sub r10, r15
    r10 = t96;

    // 0x1420372f1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2990;

    // 0x1420372f5: mov r11, rsi
    r11 = v5106;

    // 0x1420372f8: xor r11, r9
    r11 = v5104;

    // 0x1420372ff: mov rcx, r11
    rcx = v5117;

    // 0x142037306: mov r8, r11
    r8 = v5117;

    // 0x14203731a: add rdi, r10
    rdi = t97;

    // 0x14203732e: mov r11, rsi
    r11 = v5106;

    // 0x142037331: xor r11, r10
    r11 = v5167;

    // 0x142037338: mov rcx, r11
    rcx = v5178;

    // 0x14203733f: mov r9, r11
    r9 = v5178;

    // 0x14203735d: mov r11, rsi
    r11 = v5106;

    // 0x142037360: xor r11, r10
    r11 = v5225;

    // 0x142037367: mov rcx, r11
    rcx = v5236;

    // 0x14203736e: mov rbx, r11
    rbx = v5236;

    // 0x1420373a3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2880;

    // 0x1420373aa: lea r10, [r15 + rdi]
    r10 = v5088;

    // 0x1420373b8: sub rbx, r10
    rbx = t98;

    // 0x1420373c3: mov r13, rax
    r13 = v5328;

    // 0x1420373db: mov rax, rsi
    rax = v5106;

    // 0x1420373de: xor rax, r8
    rax = v5356;

    // 0x1420373e5: mov rcx, rax
    rcx = v5367;

    // 0x1420373ec: mov r14, rax
    r14 = v5367;

    // 0x142037415: mov rdx, rcx
    rdx = v5438;

    // 0x142037422: xor rsi, rax
    rsi = v5442;

    // 0x142037429: mov rcx, rsi
    rcx = v5451;

    // 0x142037430: mov r14, rsi
    r14 = v5451;

    // 0x142037451: mov rax, r14
    rax = v5500;

    // 0x142037454: sub rax, r15
    rax = t99;

    // 0x142037457: sub rax, rdi
    rax = v5520;

    // 0x14203745a: sub rax, rbx
    rax = v5528;

    // 0x142037467: add rcx, rax
    rcx = t100;

    // 0x14203746a: add r10, qword ptr [rbp - 0x78]
    r10 = t101;

    // 0x14203746e: add r10, rbx
    r10 = v5554;

    // 0x14203747b: add rax, r10
    rax = t102;

    // 0x14203747e: mov rsi, rdx
    rsi = v5482;

    // 0x142037489: add rax, rcx
    rax = v5572;

    // 0x142037493: mov r11, qword ptr [rbp - 0x90]
    r11 = v3443;

    // 0x14203749a: mov rax, r11
    rax = v5616;

    // 0x14203749d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3003;

    // 0x1420374a1: sub rax, rdi
    rax = t103;

    // 0x1420374a9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2805;

    // 0x1420374ad: mov rcx, rdx
    rcx = v5634;

    // 0x1420374b0: sub rcx, rdi
    rcx = t104;

    // 0x1420374b3: sub rcx, rax
    rcx = v5638;

    // 0x1420374b6: mov r8, rsi
    r8 = v5580;

    // 0x1420374b9: or r8, r13
    r8 = v5334;

    // 0x1420374bc: mov rsi, r8
    rsi = v5656;

    // 0x1420374c6: mov r13, qword ptr [rbp - 0x60]
    r13 = v5014;

    // 0x1420374ca: or rsi, r13
    rsi = v5676;

    // 0x1420374cd: or rsi, qword ptr [rbp - 0x58]
    rsi = v4901;

    // 0x1420374d5: add rax, rdi
    rax = v5620;

    // 0x1420374d8: add rsi, rax
    rsi = v5696;

    // 0x1420374e2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3655;

    // 0x1420374ea: mov r9, qword ptr [rbp - 0x40]
    r9 = v2973;

    // 0x1420374ee: sub r9, rdx
    r9 = t105;

    // 0x1420374f1: mov r14, rdx
    r14 = v5634;

    // 0x142037501: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2931;

    // 0x14203750f: or r12, qword ptr [rbp - 0x80]
    r12 = t106;

    // 0x142037516: or r12, qword ptr [rbp - 0x88]
    r12 = t107;

    // 0x14203751d: setne dl
    rdx = t108;

    // 0x142037520: or dl, sil
    rdx = t109;

    // 0x142037523: and dl, al
    rdx = t110;

    // 0x142037529: movzx ebx, dl
    rbx = t111;

    // 0x14203752c: and ebx, r10d
    rbx = t112;

    // 0x142037539: mov rsi, r11
    rsi = v5616;

    // 0x142037543: mov rcx, rsi
    rcx = v5846;

    // 0x14203754a: mov rax, rsi
    rax = v5846;

    // 0x142037554: or rbx, r8
    rbx = v5828;

    // 0x142037557: imul rbx, r9
    rbx = t113;

    // 0x14203756c: mov rsi, r11
    rsi = v5616;

    // 0x142037576: mov rcx, rsi
    rcx = v5908;

    // 0x14203757d: mov r15, rsi
    r15 = v5908;

    // 0x1420375ab: add rbx, r14
    rbx = t114;

    // 0x1420375b8: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2818;

    // 0x1420375d5: mov r9, r14
    r9 = v5995;

    // 0x1420375e5: mov rcx, rdx
    rcx = v5966;

    // 0x14203760b: mov r8, r14
    r8 = v5995;

    // 0x142037652: mov rax, r12
    rax = v6207;

    // 0x142037663: mov rsi, r14
    rsi = v5995;

    // 0x142037671: or r10, r13
    r10 = v5821;

    // 0x142037674: imul r10, r12
    r10 = v6242;

    // 0x142037686: add rax, rsi
    rax = v6255;

    // 0x142037689: sub r12, rsi
    r12 = v6271;

    // 0x142037691: add r12, rax
    r12 = v6283;

    // 0x142037694: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3141;

    // 0x14203769b: mov rax, qword ptr [rbp - 0xc0]
    rax = v4046;

    // 0x1420376aa: add r10, rax
    r10 = v6313;

    // 0x1420376ce: mov rsi, rax
    rsi = v6346;

    // 0x14203772e: mov rcx, rdx
    rcx = v6502;

    // 0x142037738: mov r9, qword ptr [rbp - 0x58]
    r9 = v4901;

    // 0x142037743: mov r13, qword ptr [rbp - 0x18]
    r13 = v2990;

    // 0x142037751: lea rsi, [r10 + rcx]
    rsi = v6327;

    // 0x142037755: sub rdx, rcx
    rdx = v6531;

    // 0x142037758: sub rax, rcx
    rax = v6545;

    // 0x14203775b: sub r13, rcx
    r13 = v6553;

    // 0x14203775e: mov r14, qword ptr [rbp - 0x60]
    r14 = v5014;

    // 0x142037766: add rsi, rdx
    rsi = v6561;

    // 0x142037769: sub rax, rdx
    rax = v6571;

    // 0x14203776c: mov rcx, r13
    rcx = v6579;

    // 0x14203776f: sub rcx, rdx
    rcx = v6609;

    // 0x142037772: mov r10, qword ptr [rbp - 0x48]
    r10 = v5328;

    // 0x14203777a: add rsi, rax
    rsi = v6593;

    // 0x14203777d: sub rcx, rax
    rcx = v6611;

    // 0x142037780: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5482;

    // 0x142037788: add rcx, rsi
    rcx = v6625;

    // 0x1420377a0: mov r13, qword ptr [rbp - 0x50]
    r13 = v3003;

    // 0x1420377a4: sub rax, r13
    rax = t115;

    // 0x1420377b1: add rcx, rax
    rcx = t116;

    // 0x1420377d8: lea rax, [rcx + r13]
    rax = v6675;

    // 0x1420377dc: sub r8, rax
    r8 = t117;

    // 0x1420377e9: add rdx, r8
    rdx = t118;

    // 0x1420377f0: sub rsi, rax
    rsi = t119;

    // 0x1420377f3: sub rsi, rdx
    rsi = v6740;

    // 0x142037800: add r8, rsi
    r8 = t120;

    // 0x142037803: imul r13, rdi
    r13 = t121;

    // 0x142037807: add rax, rdx
    rax = v6716;

    // 0x14203780a: add rdx, rcx
    rdx = v6704;

    // 0x142037811: add rax, r8
    rax = v6770;

    // 0x142037814: add rdx, r8
    rdx = v6786;

    // 0x142037817: sub r13, rdx
    r13 = v6766;

    // 0x14203781e: add rax, r13
    rax = v6790;

    // 0x142037821: add r13, rdx
    r13 = v6798;

    // 0x14203782b: add r13, rax
    r13 = v6818;

    // 0x14203782e: mov r15, qword ptr [rbp - 0x70]
    r15 = v2805;

    // 0x142037832: mov eax, r15d
    rax = t122;

    // 0x142037835: and eax, 0x32a02524
    rax = t123;

    // 0x14203783a: add eax, eax
    rax = t124;

    // 0x142037841: lea ebx, [r15 + rdx]
    rbx = t125;

    // 0x142037845: and ebx, r11d
    rbx = t126;

    // 0x142037848: neg eax
    rax = t127;

    // 0x14203784a: add eax, r15d
    rax = t128;

    // 0x14203784d: add eax, 0x72a02524
    rax = t129;

    // 0x142037852: and eax, r11d
    rax = t130;

    // 0x142037855: mov rcx, r15
    rcx = v6854;

    // 0x142037858: shr rcx, 0x1f
    rcx = t131;

    // 0x14203785c: mov rdi, r15
    rdi = v6854;

    // 0x14203785f: shr rdi, 0x1e
    rdi = t132;

    // 0x142037863: and edi, 0x3a7dcda3
    rdi = t133;

    // 0x14203786d: setb sil
    rsi = t134;

    // 0x142037875: seta dl
    rdx = t135;

    // 0x142037882: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3809;

    // 0x142037889: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4154;

    // 0x142037894: add ecx, esi
    rcx = t136;

    // 0x14203789c: lea r9d, [rcx + r8]
    r9 = t137;

    // 0x1420378a0: mov r10d, r9d
    r10 = t137;

    // 0x1420378a3: and r10d, r11d
    r10 = t138;

    // 0x1420378a6: sub r9d, edi
    r9 = t139;

    // 0x1420378a9: sub r9d, edx
    r9 = t140;

    // 0x1420378ac: and r11d, r9d
    r11 = t141;

    // 0x1420378af: shl r9, 0x1f
    r9 = t142;

    // 0x1420378b3: or rax, r9
    rax = t143;

    // 0x1420378b6: mov r9, r15
    r9 = v6854;

    // 0x1420378b9: shr r9, 0x3e
    r9 = t144;

    // 0x1420378bd: shr r15, 0x3d
    r15 = t145;

    // 0x1420378c1: and r15b, 2
    r15 = t146;

    // 0x1420378c8: setb bl
    rbx = t147;

    // 0x1420378d1: sete cl
    rcx = t148;

    // 0x1420378d4: and sil, cl
    rsi = t149;

    // 0x1420378d7: or sil, bl
    rsi = t150;

    // 0x1420378dd: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2673;

    // 0x1420378e4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5597;

    // 0x1420378ee: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5704;

    // 0x1420378f9: mov r10, qword ptr [rbp - 0x38]
    r10 = v5974;

    // 0x14203790b: mov r10, qword ptr [rbp - 0x18]
    r10 = v6647;

    // 0x14203791d: mov r12, rcx
    r12 = v7129;

    // 0x142037920: seta cl
    rcx = t151;

    // 0x142037923: add edi, edx
    rdi = t152;

    // 0x142037925: neg edi
    rdi = t153;

    // 0x14203792d: sete bl
    rbx = t154;

    // 0x142037930: and dl, bl
    rdx = t155;

    // 0x142037932: or dl, cl
    rdx = t156;

    // 0x142037934: or dl, r15b
    rdx = t157;

    // 0x142037937: add sil, r9b
    rsi = t158;

    // 0x14203793a: not dl
    rdx = t159;

    // 0x14203793c: add dl, sil
    rdx = t160;

    // 0x142037949: and rax, rcx
    rax = t161;

    // 0x14203794c: movzx ecx, dl
    rcx = t162;

    // 0x14203794f: shl rcx, 0x3e
    rcx = t163;

    // 0x142037953: or rax, rcx
    rax = t164;

    // 0x142037956: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5748;

    // 0x14203795a: or rcx, qword ptr [rbp - 0x68]
    rcx = v2931;

    // 0x14203795e: or rcx, r14
    rcx = v7304;

    // 0x142037961: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5656;

    // 0x142037968: or rcx, r9
    rcx = v7311;

    // 0x14203796b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4901;

    // 0x14203796f: or rcx, rsi
    rcx = v7320;

    // 0x142037972: mov rdx, rcx
    rdx = v7329;

    // 0x142037975: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3016;

    // 0x14203797c: sub rcx, rax
    rcx = t165;

    // 0x14203797f: imul rcx, rdx
    rcx = v7340;

    // 0x142037983: add rcx, rax
    rcx = t166;

    // 0x142037998: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4586;

    // 0x1420379a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5500;

    // 0x1420379b1: sub rcx, rax
    rcx = v7389;

    // 0x1420379b4: mov rdi, rcx
    rdi = v7397;

    // 0x1420379cd: add rdx, rax
    rdx = v7421;

    // 0x1420379dd: add rax, rcx
    rax = v7439;

    // 0x1420379f2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4610;

    // 0x142037a19: lea rdx, [rdi + rcx]
    rdx = v7488;

    // 0x142037a21: sub rdi, rdx
    rdi = v7484;

    // 0x142037a2e: add rsi, rdi
    rsi = v7504;

    // 0x142037a35: sub rdi, rsi
    rdi = v7496;

    // 0x142037a38: add rdi, rcx
    rdi = v7488;

    // 0x142037a3f: add rax, qword ptr [rbp - 0xf0]
    rax = v3303;

    // 0x142037a46: add rax, rdx
    rax = v7538;

    // 0x142037a49: add rax, rsi
    rax = v7546;

    // 0x142037a4c: add rax, rdi
    rax = v7554;

    // 0x142037a5c: add rcx, r8
    rcx = t167;

    // 0x142037a66: pop rbp
    rbp = v2057;

    // 0x14045ac7d: mov rsp, r12
    rsp = v7205;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7144;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v7157;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7181;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6846;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7352;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045ac8d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t168;
    *(uint8_t*)0x7fff001fee4e = t169;
    *(uint8_t*)0x7fff001fee4d = t170;
    *(uint8_t*)0x7fff001fee4c = t171;
    *(uint8_t*)0x7fff001fee4b = t172;
    *(uint8_t*)0x7fff001fee4a = t173;
    *(uint8_t*)0x7fff001fee49 = t174;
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
    *(uint8_t*)0x7fff001fee77 = t175;
    *(uint8_t*)0x7fff001fee76 = t176;
    *(uint8_t*)0x7fff001fee75 = t177;
    *(uint8_t*)0x7fff001fee74 = t178;
    *(uint8_t*)0x7fff001fee73 = t179;
    *(uint8_t*)0x7fff001fee72 = t180;
    *(uint8_t*)0x7fff001fee71 = t181;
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
    *(uint8_t*)0x7fff001fee97 = t182;
    *(uint8_t*)0x7fff001fee96 = t183;
    *(uint8_t*)0x7fff001fee95 = t184;
    *(uint8_t*)0x7fff001fee94 = t185;
    *(uint8_t*)0x7fff001fee93 = t186;
    *(uint8_t*)0x7fff001fee92 = t187;
    *(uint8_t*)0x7fff001fee91 = t188;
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
    *(uint8_t*)0x7fff001feecf = t189;
    *(uint8_t*)0x7fff001feece = t190;
    *(uint8_t*)0x7fff001feecd = t191;
    *(uint8_t*)0x7fff001feecc = t192;
    *(uint8_t*)0x7fff001feecb = t193;
    *(uint8_t*)0x7fff001feeca = t194;
    *(uint8_t*)0x7fff001feec9 = t195;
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
    *(uint8_t*)0x7fff001fee27 = t196;
    *(uint8_t*)0x7fff001fee26 = t197;
    *(uint8_t*)0x7fff001fee25 = t198;
    *(uint8_t*)0x7fff001fee24 = t199;
    *(uint8_t*)0x7fff001fee23 = t200;
    *(uint8_t*)0x7fff001fee22 = t201;
    *(uint8_t*)0x7fff001fee21 = t202;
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
    *(uint8_t*)0x7fff001fef2f = t203;
    *(uint8_t*)0x7fff001fef2e = t204;
    *(uint8_t*)0x7fff001fef2d = t205;
    *(uint8_t*)0x7fff001fef2c = t206;
    *(uint8_t*)0x7fff001fef2b = t207;
    *(uint8_t*)0x7fff001fef2a = t208;
    *(uint8_t*)0x7fff001fef29 = t209;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t210;
    *(uint8_t*)0x7fff001fef3e = t211;
    *(uint8_t*)0x7fff001fef3d = t212;
    *(uint8_t*)0x7fff001fef3c = t213;
    *(uint8_t*)0x7fff001fef3b = t214;
    *(uint8_t*)0x7fff001fef3a = t215;
    *(uint8_t*)0x7fff001fef39 = t216;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t217;
    *(uint8_t*)0x7fff001fef46 = t218;
    *(uint8_t*)0x7fff001fef45 = t219;
    *(uint8_t*)0x7fff001fef44 = t220;
    *(uint8_t*)0x7fff001fef43 = t221;
    *(uint8_t*)0x7fff001fef42 = t222;
    *(uint8_t*)0x7fff001fef41 = t223;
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
    *(uint8_t*)0x7fff001fef67 = t224;
    *(uint8_t*)0x7fff001fef66 = t225;
    *(uint8_t*)0x7fff001fef65 = t226;
    *(uint8_t*)0x7fff001fef64 = t227;
    *(uint8_t*)0x7fff001fef63 = t228;
    *(uint8_t*)0x7fff001fef62 = t229;
    *(uint8_t*)0x7fff001fef61 = t230;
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
    *(uint8_t*)0x7fff001fef97 = t231;
    *(uint8_t*)0x7fff001fef96 = t232;
    *(uint8_t*)0x7fff001fef95 = t233;
    *(uint8_t*)0x7fff001fef94 = t234;
    *(uint8_t*)0x7fff001fef93 = t235;
    *(uint8_t*)0x7fff001fef92 = t236;
    *(uint8_t*)0x7fff001fef91 = t237;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t238;
    *(uint8_t*)0x7fff001fef9e = t239;
    *(uint8_t*)0x7fff001fef9d = t240;
    *(uint8_t*)0x7fff001fef9c = t241;
    *(uint8_t*)0x7fff001fef9b = t242;
    *(uint8_t*)0x7fff001fef9a = t243;
    *(uint8_t*)0x7fff001fef99 = t244;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t245;
    *(uint8_t*)0x7fff001fefb6 = t246;
    *(uint8_t*)0x7fff001fefb5 = t247;
    *(uint8_t*)0x7fff001fefb4 = t248;
    *(uint8_t*)0x7fff001fefb3 = t249;
    *(uint8_t*)0x7fff001fefb2 = t250;
    *(uint8_t*)0x7fff001fefb1 = t251;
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

    // 0x1403afca1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422b8a01: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422b8a12: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142036b49: push rbp
    *(uint8_t*)0x7fff001fee37 = t224;
    *(uint8_t*)0x7fff001fee36 = t225;
    *(uint8_t*)0x7fff001fee35 = t226;
    *(uint8_t*)0x7fff001fee34 = t227;
    *(uint8_t*)0x7fff001fee33 = t228;
    *(uint8_t*)0x7fff001fee32 = t229;
    *(uint8_t*)0x7fff001fee31 = t230;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142036b58: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x9e;
    *(uint8_t*)0x7fff001fedbe = 0xbe;
    *(uint8_t*)0x7fff001fedbd = 0x18;
    *(uint8_t*)0x7fff001fedbc = 0x36;
    *(uint8_t*)0x7fff001fedbb = 0xf2;
    *(uint8_t*)0x7fff001fedba = 0x59;
    *(uint8_t*)0x7fff001fedb9 = 0xd7;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x142036b61: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t252;
    *(uint8_t*)0x7fff001fedc6 = t253;
    *(uint8_t*)0x7fff001fedc5 = t254;
    *(uint8_t*)0x7fff001fedc4 = t255;
    *(uint8_t*)0x7fff001fedc3 = t256;
    *(uint8_t*)0x7fff001fedc2 = t257;
    *(uint8_t*)0x7fff001fedc1 = t258;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x142036baf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x90115f78592c485e;

    // 0x142036bb9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2880;

    // 0x142036bca: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xea456663ed0a7bc4;

    // 0x142036bde: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xea456663ed0a7bc3;

    // 0x142036be5: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2931;

    // 0x142036c01: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t259;
    *(uint8_t*)0x7fff001fedf6 = t260;
    *(uint8_t*)0x7fff001fedf5 = t261;
    *(uint8_t*)0x7fff001fedf4 = t262;
    *(uint8_t*)0x7fff001fedf3 = t263;
    *(uint8_t*)0x7fff001fedf2 = t264;
    *(uint8_t*)0x7fff001fedf1 = t265;
    *(uint64_t*)0x7fff001fedf0 = v2973;

    // 0x142036c1d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2990;

    // 0x142036c29: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t266;
    *(uint8_t*)0x7fff001fede6 = t267;
    *(uint8_t*)0x7fff001fede5 = t268;
    *(uint8_t*)0x7fff001fede4 = t269;
    *(uint8_t*)0x7fff001fede3 = t270;
    *(uint8_t*)0x7fff001fede2 = t271;
    *(uint8_t*)0x7fff001fede1 = t272;
    *(uint64_t*)0x7fff001fede0 = v3003;

    // 0x142036c35: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t273;
    *(uint8_t*)0x7fff001fed36 = t274;
    *(uint8_t*)0x7fff001fed35 = t275;
    *(uint8_t*)0x7fff001fed34 = t276;
    *(uint8_t*)0x7fff001fed33 = t277;
    *(uint8_t*)0x7fff001fed32 = t278;
    *(uint8_t*)0x7fff001fed31 = t279;
    *(uint64_t*)0x7fff001fed30 = v3016;

    // 0x142036c46: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fed27 = t259;
    *(uint8_t*)0x7fff001fed26 = t260;
    *(uint8_t*)0x7fff001fed25 = t261;
    *(uint8_t*)0x7fff001fed24 = t262;
    *(uint8_t*)0x7fff001fed23 = t263;
    *(uint8_t*)0x7fff001fed22 = t264;
    *(uint8_t*)0x7fff001fed21 = t265;
    *(uint64_t*)0x7fff001fed20 = v2973;

    // 0x142036c7e: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001fed27 = t266;
    *(uint8_t*)0x7fff001fed26 = t267;
    *(uint8_t*)0x7fff001fed25 = t268;
    *(uint8_t*)0x7fff001fed24 = t269;
    *(uint8_t*)0x7fff001fed23 = t270;
    *(uint8_t*)0x7fff001fed22 = t271;
    *(uint8_t*)0x7fff001fed21 = t272;
    *(uint64_t*)0x7fff001fed20 = v3003;

    // 0x142036ccd: mov qword ptr [rdi + r9], rsi
    *(uint64_t*)0x7fff001fed20 = v3160;

    // 0x142036cd1: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x6e;
    *(uint8_t*)0x7fff001fed56 = 0x85;
    *(uint8_t*)0x7fff001fed55 = 0x8b;
    *(uint8_t*)0x7fff001fed54 = 0xc8;
    *(uint8_t*)0x7fff001fed53 = 0x1b;
    *(uint8_t*)0x7fff001fed52 = 0x92;
    *(uint8_t*)0x7fff001fed51 = 0x64;
    *(uint64_t*)0x7fff001fed50 = v3141;

    // 0x142036d0f: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x7fff001fed27 = 0x6e;
    *(uint8_t*)0x7fff001fed26 = 0x85;
    *(uint8_t*)0x7fff001fed25 = 0x8b;
    *(uint8_t*)0x7fff001fed24 = 0xc8;
    *(uint8_t*)0x7fff001fed23 = 0x1b;
    *(uint8_t*)0x7fff001fed22 = 0x92;
    *(uint8_t*)0x7fff001fed21 = 0x64;
    *(uint64_t*)0x7fff001fed20 = v3141;

    // 0x142036d47: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x142036de8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3483;

    // 0x142036e03: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x73;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xed;
    *(uint64_t*)0x7fff001fee00 = v3523;

    // 0x142036e37: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x6e;
    *(uint8_t*)0x7fff001feda6 = 0x85;
    *(uint8_t*)0x7fff001feda5 = 0x8b;
    *(uint8_t*)0x7fff001feda4 = 0xc8;
    *(uint8_t*)0x7fff001feda3 = 0x1b;
    *(uint8_t*)0x7fff001feda2 = 0x92;
    *(uint8_t*)0x7fff001feda1 = 0x64;
    *(uint64_t*)0x7fff001feda0 = v3443;

    // 0x142036e6d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x2c;
    *(uint8_t*)0x7fff001fee0e = 0x60;
    *(uint8_t*)0x7fff001fee0d = 0x99;
    *(uint8_t*)0x7fff001fee0c = 0x97;
    *(uint64_t*)0x7fff001fee08 = v3655;

    // 0x142036e9f: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3303;

    // 0x142036ea9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x142036ede: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x31;
    *(uint8_t*)0x7fff001fed4e = 0x98;
    *(uint8_t*)0x7fff001fed4d = 0xc;
    *(uint8_t*)0x7fff001fed4c = 0xbf;
    *(uint8_t*)0x7fff001fed4b = 0x17;
    *(uint8_t*)0x7fff001fed4a = 0xc;
    *(uint8_t*)0x7fff001fed49 = 0x79;
    *(uint64_t*)0x7fff001fed48 = v3809;

    // 0x142036f6f: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142036f78: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142036fc4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xb4;
    *(uint8_t*)0x7fff001fed76 = 0x73;
    *(uint8_t*)0x7fff001fed75 = 0xee;
    *(uint8_t*)0x7fff001fed74 = 0x7a;
    *(uint8_t*)0x7fff001fed73 = 0xc7;
    *(uint8_t*)0x7fff001fed72 = 0xc8;
    *(uint8_t*)0x7fff001fed71 = 0xba;
    *(uint64_t*)0x7fff001fed70 = v4046;

    // 0x142036fe8: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xb4;
    *(uint8_t*)0x7fff001fed5e = 0x73;
    *(uint8_t*)0x7fff001fed5d = 0xee;
    *(uint8_t*)0x7fff001fed5c = 0x7a;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0xc8;
    *(uint8_t*)0x7fff001fed59 = 0xba;
    *(uint64_t*)0x7fff001fed58 = v4154;

    // 0x14203711a: cmp r11, rcx
    *(bytes<0>*)<sym> = t280;

    // 0x142037120: and eax, esi
    *(bytes<0>*)<sym> = t281;

    // 0x142037158: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x1;
    *(uint8_t*)0x7fff001fed66 = 0xec;
    *(uint8_t*)0x7fff001fed65 = 0x91;
    *(uint8_t*)0x7fff001fed64 = 0x6a;
    *(uint8_t*)0x7fff001fed63 = 0x14;
    *(uint8_t*)0x7fff001fed62 = 0x2e;
    *(uint8_t*)0x7fff001fed61 = 0xd5;
    *(uint64_t*)0x7fff001fed60 = v4586;

    // 0x142037167: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4610;

    // 0x1420371fa: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t282;
    *(uint8_t*)0x7fff001fedae = t283;
    *(uint8_t*)0x7fff001fedad = t284;
    *(uint8_t*)0x7fff001fedac = t285;
    *(uint8_t*)0x7fff001fedab = t286;
    *(uint8_t*)0x7fff001fedaa = t287;
    *(uint8_t*)0x7fff001feda9 = t288;
    *(uint64_t*)0x7fff001feda8 = v4779;

    // 0x14203723d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t289;
    *(uint8_t*)0x7fff001fedb6 = t290;
    *(uint8_t*)0x7fff001fedb5 = t291;
    *(uint8_t*)0x7fff001fedb4 = t292;
    *(uint8_t*)0x7fff001fedb3 = t293;
    *(uint8_t*)0x7fff001fedb2 = t294;
    *(uint8_t*)0x7fff001fedb1 = t295;
    *(uint64_t*)0x7fff001fedb0 = v4859;

    // 0x142037244: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x3a;
    *(uint8_t*)0x7fff001fed9e = 0x14;
    *(uint8_t*)0x7fff001fed9d = 0xb9;
    *(uint8_t*)0x7fff001fed9c = 0x69;
    *(uint8_t*)0x7fff001fed9b = 0x77;
    *(uint8_t*)0x7fff001fed9a = 0x8e;
    *(uint8_t*)0x7fff001fed99 = 0x54;
    *(uint64_t*)0x7fff001fed98 = v4606;

    // 0x14203724d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x50;

    // 0x142037253: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4901;

    // 0x1420372b1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5014;

    // 0x1420373c6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5328;

    // 0x14203740f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7fb06f36085014c6;

    // 0x14203744a: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xd7;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0xb3;
    *(uint8_t*)0x7fff001fed7c = 0x4f;
    *(uint8_t*)0x7fff001fed7b = 0x48;
    *(uint8_t*)0x7fff001fed7a = 0x57;
    *(uint8_t*)0x7fff001fed79 = 0xf4;
    *(uint64_t*)0x7fff001fed78 = v5500;

    // 0x142037481: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5482;

    // 0x14203748c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t296;
    *(uint8_t*)0x7fff001fed86 = t297;
    *(uint8_t*)0x7fff001fed85 = t298;
    *(uint8_t*)0x7fff001fed84 = t299;
    *(uint8_t*)0x7fff001fed83 = t300;
    *(uint8_t*)0x7fff001fed82 = t301;
    *(uint8_t*)0x7fff001fed81 = t302;
    *(uint64_t*)0x7fff001fed80 = v5597;

    // 0x1420374bf: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5656;

    // 0x1420374db: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t303;
    *(uint8_t*)0x7fff001fed8e = t304;
    *(uint8_t*)0x7fff001fed8d = t305;
    *(uint8_t*)0x7fff001fed8c = t306;
    *(uint8_t*)0x7fff001fed8b = t307;
    *(uint8_t*)0x7fff001fed8a = t308;
    *(uint8_t*)0x7fff001fed89 = t309;
    *(uint64_t*)0x7fff001fed88 = v5704;

    // 0x1420374fd: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5748;

    // 0x142037529: movzx ebx, dl
    *(bytes<0>*)<sym> = t310;
    *(bytes<0>*)<sym> = t311;

    // 0x14203752c: and ebx, r10d
    *(bytes<0>*)<sym> = t312;

    // 0x1420375ae: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t313;
    *(uint8_t*)0x7fff001fedfe = t314;
    *(uint8_t*)0x7fff001fedfd = t315;
    *(uint8_t*)0x7fff001fedfc = t316;
    *(uint8_t*)0x7fff001fedfb = t317;
    *(uint8_t*)0x7fff001fedfa = t318;
    *(uint8_t*)0x7fff001fedf9 = t319;
    *(uint64_t*)0x7fff001fedf8 = v5974;

    // 0x1420375c5: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint32_t*)0x7fff001fee08 = 0x1ff000;

    // 0x1420375e2: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint32_t*)0x7fff001fee00 = 0xfffe;

    // 0x1420375f3: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x142037619: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x14203761e: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x1420376d7: cmp dword ptr [rbp - 0x28], edx
    *(bytes<0>*)<sym> = 0xfd52006f;

    // 0x1420376f6: cmp dword ptr [rbp - 0x30], edi
    *(bytes<0>*)<sym> = 0xb119bfe1;

    // 0x1420376fc: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x4ee6401f;

    // 0x14203778b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xb4;
    *(uint8_t*)0x7fff001fee1e = 0x73;
    *(uint8_t*)0x7fff001fee1d = 0xee;
    *(uint8_t*)0x7fff001fee1c = 0x7a;
    *(uint8_t*)0x7fff001fee1b = 0xc7;
    *(uint8_t*)0x7fff001fee1a = 0xc8;
    *(uint8_t*)0x7fff001fee19 = 0xba;
    *(uint64_t*)0x7fff001fee18 = v6647;

    // 0x142037832: mov eax, r15d
    *(bytes<0>*)<sym> = t320;

    // 0x142037835: and eax, 0x32a02524
    *(bytes<0>*)<sym> = t321;

    // 0x14203783a: add eax, eax
    *(bytes<0>*)<sym> = t322;

    // 0x142037841: lea ebx, [r15 + rdx]
    *(bytes<0>*)<sym> = t323;

    // 0x142037845: and ebx, r11d
    *(bytes<0>*)<sym> = t324;

    // 0x142037848: neg eax
    *(bytes<0>*)<sym> = t325;

    // 0x14203784a: add eax, r15d
    *(bytes<0>*)<sym> = t326;

    // 0x14203784d: add eax, 0x72a02524
    *(bytes<0>*)<sym> = t327;

    // 0x142037852: and eax, r11d
    *(bytes<0>*)<sym> = t328;

    // 0x142037863: and edi, 0x3a7dcda3
    *(bytes<0>*)<sym> = t329;

    // 0x14203786b: cmp ebx, edx
    *(bytes<0>*)<sym> = t330;

    // 0x142037873: cmp eax, ebx
    *(bytes<0>*)<sym> = t331;

    // 0x142037890: mov qword ptr [r8 + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6988;

    // 0x142037894: add ecx, esi
    *(bytes<0>*)<sym> = t332;

    // 0x14203789c: lea r9d, [rcx + r8]
    *(bytes<0>*)<sym> = t333;

    // 0x1420378a3: and r10d, r11d
    *(bytes<0>*)<sym> = t334;

    // 0x1420378a6: sub r9d, edi
    *(bytes<0>*)<sym> = t335;

    // 0x1420378a9: sub r9d, edx
    *(bytes<0>*)<sym> = t336;

    // 0x1420378ac: and r11d, r9d
    *(bytes<0>*)<sym> = t337;

    // 0x1420378c5: cmp r10d, r8d
    *(bytes<0>*)<sym> = t338;

    // 0x1420378cb: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t339;

    // 0x1420378da: cmp r11d, r10d
    *(bytes<0>*)<sym> = t340;

    // 0x1420378eb: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t341;
    *(uint8_t*)0x7fff001fee46 = t342;
    *(uint8_t*)0x7fff001fee45 = t343;
    *(uint8_t*)0x7fff001fee44 = t344;
    *(uint8_t*)0x7fff001fee43 = t345;
    *(uint8_t*)0x7fff001fee42 = t346;
    *(uint8_t*)0x7fff001fee41 = t347;
    *(uint64_t*)0x7fff001fee40 = v7131;

    // 0x1420378f5: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t348;
    *(uint8_t*)0x7fff001fee4e = t349;
    *(uint8_t*)0x7fff001fee4d = t350;
    *(uint8_t*)0x7fff001fee4c = t351;
    *(uint8_t*)0x7fff001fee4b = t352;
    *(uint8_t*)0x7fff001fee4a = t353;
    *(uint8_t*)0x7fff001fee49 = t354;
    *(uint64_t*)0x7fff001fee48 = v7144;

    // 0x1420378fd: mov qword ptr [rcx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t355;
    *(uint8_t*)0x7fff001feece = t356;
    *(uint8_t*)0x7fff001feecd = t357;
    *(uint8_t*)0x7fff001feecc = t358;
    *(uint8_t*)0x7fff001feecb = t359;
    *(uint8_t*)0x7fff001feeca = t360;
    *(uint8_t*)0x7fff001feec9 = t361;
    *(uint64_t*)0x7fff001feec8 = v7157;

    // 0x142037904: mov qword ptr [rcx + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6303;

    // 0x14203790f: mov qword ptr [rcx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v7181;

    // 0x142037916: mov qword ptr [rcx + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t362;
    *(uint8_t*)0x7fff001fef9e = t363;
    *(uint8_t*)0x7fff001fef9d = t364;
    *(uint8_t*)0x7fff001fef9c = t365;
    *(uint8_t*)0x7fff001fef9b = t366;
    *(uint8_t*)0x7fff001fef9a = t367;
    *(uint8_t*)0x7fff001fef99 = t368;
    *(uint64_t*)0x7fff001fef98 = v6846;

    // 0x142037923: add edi, edx
    *(bytes<0>*)<sym> = t369;

    // 0x142037925: neg edi
    *(bytes<0>*)<sym> = t370;

    // 0x142037927: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t371;

    // 0x14203794c: movzx ecx, dl
    *(bytes<0>*)<sym> = t372;
    *(bytes<0>*)<sym> = t373;

    // 0x142037986: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
    *(uint64_t*)0x7fff001fefb0 = v7352;

    // 0x1420379e0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xba;
    *(uint8_t*)0x7fff001fefde = 0x16;
    *(uint8_t*)0x7fff001fefdd = 0x6e;
    *(uint8_t*)0x7fff001fefdc = 0xa9;
    *(uint8_t*)0x7fff001fefdb = 0x88;
    *(uint8_t*)0x7fff001fefda = 0x69;
    *(uint8_t*)0x7fff001fefd9 = 0xba;
    *(uint64_t*)0x7fff001fefd8 = v7447;

    // 0x14045ac80: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x14045ac85;

    // 0x14045ac8d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x14045ac91;

    // 0xb473ee7ac7c8d1e1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x78;
```
