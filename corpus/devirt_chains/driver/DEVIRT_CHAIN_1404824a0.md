# Devirtualized pseudocode — chain driver_1404824a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404824a0` |
| seed | `0xe048854bae357ee6` |
| insns_emulated | `4000` |
| expected_insns | `907` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbb7ba0adc37bc1ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 861 |
| raw mem_writes | 7139 |
| stmts after lifting | 8000 |
| constant-only writes before fold | 7190 |
| constant-only writes after fold  | 7190 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 6620 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xbb7ba0adc37baa20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbb7ba0adc37bc1d0
```

## CSE common sub-expressions

```
    t1 = (v3939 >> 0x20)
    t2 = (v3906 & v3964)
    t3 = (v3980 >> 0x21)
    t4 = zext<?>(v3997)
    t5 = (v3908 & v3964)
    t6 = (v4021 << 0x21)
    t7 = (v4029 | v4006)
    t8 = (v4036 - v3738)
    t9 = (v4103 ^ v4101)
   t10 = (v4105 * v4101)
   t11 = (v4116 >> 0x3c)
   t12 = (v4125 >> 0x20)
   t13 = (v4127 >> (zext<64>(extract<7:0>(v4118)) & 0x3f))
   t14 = (v4143 ^ v4141)
   t15 = (v4145 * v4141)
   t16 = (v4156 >> 0x3c)
   t17 = (v4165 >> 0x20)
   t18 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t19 = (v4134 ^ v4112)
   t20 = (v4181 * v4101)
   t21 = (v4174 ^ v4152)
   t22 = (v4192 * v4141)
   t23 = (v4205 ^ v4203)
   t24 = (v4207 * v4203)
   t25 = (v4218 >> 0x3c)
   t26 = (v4227 >> 0x20)
   t27 = (v4229 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t28 = (v4236 ^ v4214)
   t29 = (v4243 * v4203)
   t30 = (v4250 ^ v4188)
   t31 = (v4263 ^ v4261)
   t32 = (v4276 * v4261)
   t33 = (v4287 >> 0x3c)
   t34 = (v4296 >> 0x20)
   t35 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t36 = (v4312 ^ v4254)
   t37 = (v4305 ^ v4283)
   t38 = (v4321 * v4261)
   t39 = (v4328 ^ v4188)
   t40 = (v4339 ^ v4332)
   t41 = (v4199 ^ v4188)
   t42 = (v4366 + v4348)
   t43 = (v4341 | v4314)
   t44 = concat(0x0, ((v4388 == 1) ? 0x1 : 0x0))
   t45 = (v4394 ^ v4392)
   t46 = (v4396 * v4392)
   t47 = (v4407 >> 0x3c)
   t48 = (v4416 >> 0x20)
   t49 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
   t50 = (v4425 ^ v4403)
   t51 = (v4432 * v4392)
   t52 = (v4439 ^ v4188)
   t53 = concat(0x0, ((v4458 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4464)
   t55 = (v4368 * v4472)
   t56 = (v4761 - v4744)
   t57 = (v5017 - v5024)
   t58 = (v5040 + v5032)
   t59 = (v5377 - v5054)
   t60 = (v5531 - v5054)
   t61 = (v5553 ^ v5549)
   t62 = (v5555 * v5549)
   t63 = (v5566 >> 0x3c)
   t64 = (v5575 >> 0x20)
   t65 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t66 = (v5591 + v5541)
   t67 = (v5584 ^ v5562)
   t68 = (v5601 * v5549)
   t69 = (v5614 ^ v5612)
   t70 = (v5616 * v5612)
   t71 = (v5627 >> 0x3c)
   t72 = (v5636 >> 0x20)
   t73 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
   t74 = (v5645 ^ v5623)
   t75 = (v5652 * v5612)
   t76 = (v5659 ^ v5608)
   t77 = (v5672 ^ v5670)
   t78 = (v5674 * v5670)
   t79 = (v5685 >> 0x3c)
   t80 = (v5694 >> 0x20)
   t81 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
   t82 = (v5710 ^ v5663)
   t83 = (v5703 ^ v5681)
   t84 = (v5719 * v5670)
   t85 = (v5726 ^ v5608)
   t86 = (v5737 ^ v5730)
   t87 = (v5782 - v5774)
   t88 = (v5739 | v5712)
   t89 = concat(0x0, ((v5814 == 1) ? 0x1 : 0x0))
   t90 = (v5827 ^ v5825)
   t91 = (v5829 * v5825)
   t92 = (v5840 >> 0x3c)
   t93 = (v5849 >> 0x20)
   t94 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
   t95 = (v5858 ^ v5836)
   t96 = (v5865 * v5825)
   t97 = (v5872 ^ v5608)
   t98 = concat(0x0, ((v5898 == 1) ? 0x1 : 0x0))
   t99 = (v5551 ^ v5904)
  t100 = (v5906 * v5904)
  t101 = (v5917 >> 0x3c)
  t102 = (v5926 >> 0x20)
  t103 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
  t104 = (v5935 ^ v5913)
  t105 = (v5951 * v5904)
  t106 = (v5958 ^ v5608)
  t107 = (v5969 - v5054)
  t108 = (v6003 + v5995)
  t109 = (v5774 + v4804)
  t110 = (v6029 + v6021)
  t111 = (v6137 * v6077)
  t112 = -(v6144)
  t113 = (v6077 - v6168)
  t114 = -(v6215)
  t115 = (v6257 - v6259)
  t116 = concat(extract<63:8>(v6200), 0x1)
  t117 = (v6309 - v6313)
  t118 = -(v6337)
  t119 = zext<?>(v6376)
  t120 = zext<?>(v6384)
  t121 = (v6439 + v6311)
  t122 = zext<?>(v6464)
  t123 = zext<?>(v6467)
  t124 = zext<?>(v6475)
  t125 = (v6499 >> 0x1d)
  t126 = zext<?>(v6508)
  t127 = zext<?>(v6511)
  t128 = zext<?>(v6519)
  t129 = zext<?>(v6522)
  t130 = concat(0x0, (((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v6574)
  t132 = zext<?>(v6590)
  t133 = zext<?>(v6599)
  t134 = (v6591 << 0x1d)
  t135 = (v6374 >> 0x3a)
  t136 = concat(0x0, extract<7:0>(v6628))
  t137 = concat(extract<63:8>(v6512), 0x0)
  t138 = concat(extract<63:8>(v6721), (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6758)
  t140 = zext<?>(v6767)
  t141 = concat(extract<63:8>(v6768), ((v6781 == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6781 == 1) ? 0x1 : 0x0)))
  t143 = concat(0x0, (((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6781 == 1) ? 0x1 : 0x0)) | (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, ((((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6781 == 1) ? 0x1 : 0x0)) | (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6628)))
  t145 = concat(0x0, (extract<7:0>(v6628) - ((((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6781 == 1) ? 0x1 : 0x0)) | (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6628))))
  t146 = (v6831 & v6614)
  t147 = zext<?>(v6841)
  t148 = (v6842 << 0x3a)
  t149 = (v6833 | v6844)
  t150 = (v6858 - v6851)
  t151 = (v6870 + v6851)
  t152 = (v6893 * v6895)
  t153 = (v6901 + v6897)
  t154 = (v6925 + v6917)
  t155 = (v6947 + v6939)
  t156 = (v7124 - v7126)
  t157 = (v7148 - v7140)
  t158 = (v7158 + v7150)
  t159 = (v5962 - v7140)
  t160 = (v7188 + v7180)
  t161 = (v7140 + v4804)
  t162 = (v7214 + v7206)
  t163 = (v7249 * v6895)
  t164 = (v7263 + v7255)
  t165 = (v7285 + v7277)
  t166 = (v7307 + v7299)
  t167 = (v7251 + v2792)
  t168 = (v7377 + v7369)
  t169 = (v7379 + v6054)
  t170 = extract<63:56>(v2048)
  t171 = extract<55:48>(v2048)
  t172 = extract<47:40>(v2048)
  t173 = extract<39:32>(v2048)
  t174 = extract<31:24>(v2048)
  t175 = extract<23:16>(v2048)
  t176 = extract<15:8>(v2048)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2058)
  t192 = extract<55:48>(v2058)
  t193 = extract<47:40>(v2058)
  t194 = extract<39:32>(v2058)
  t195 = extract<31:24>(v2058)
  t196 = extract<23:16>(v2058)
  t197 = extract<15:8>(v2058)
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v2403)
  t234 = extract<55:48>(v2403)
  t235 = extract<47:40>(v2403)
  t236 = extract<39:32>(v2403)
  t237 = extract<31:24>(v2403)
  t238 = extract<23:16>(v2403)
  t239 = extract<15:8>(v2403)
  t240 = extract<63:56>(v2059)
  t241 = extract<55:48>(v2059)
  t242 = extract<47:40>(v2059)
  t243 = extract<39:32>(v2059)
  t244 = extract<31:24>(v2059)
  t245 = extract<23:16>(v2059)
  t246 = extract<15:8>(v2059)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = (extract<31:0>(v3982) + zext<?>(v3991))
  t255 = extract<63:56>(v4054)
  t256 = extract<55:48>(v4054)
  t257 = extract<47:40>(v4054)
  t258 = extract<39:32>(v4054)
  t259 = extract<31:24>(v4054)
  t260 = extract<23:16>(v4054)
  t261 = extract<15:8>(v4054)
  t262 = extract<63:56>(v3904)
  t263 = extract<55:48>(v3904)
  t264 = extract<47:40>(v3904)
  t265 = extract<39:32>(v3904)
  t266 = extract<31:24>(v3904)
  t267 = extract<23:16>(v3904)
  t268 = extract<15:8>(v3904)
  t269 = extract<63:56>(v4348)
  t270 = extract<55:48>(v4348)
  t271 = extract<47:40>(v4348)
  t272 = extract<39:32>(v4348)
  t273 = extract<31:24>(v4348)
  t274 = extract<23:16>(v4348)
  t275 = extract<15:8>(v4348)
  t276 = (v4443 - v4450)
  t277 = (extract<31:0>(v4462) & extract<31:0>(v4390))
  t278 = extract<63:56>(v4465)
  t279 = extract<55:48>(v4465)
  t280 = extract<47:40>(v4465)
  t281 = extract<39:32>(v4465)
  t282 = extract<31:24>(v4464)
  t283 = extract<23:16>(v4464)
  t284 = extract<15:8>(v4464)
  t285 = extract<63:56>(v4817)
  t286 = extract<55:48>(v4817)
  t287 = extract<47:40>(v4817)
  t288 = extract<39:32>(v4817)
  t289 = extract<31:24>(v4817)
  t290 = extract<23:16>(v4817)
  t291 = extract<15:8>(v4817)
  t292 = extract<63:56>(v4830)
  t293 = extract<55:48>(v4830)
  t294 = extract<47:40>(v4830)
  t295 = extract<39:32>(v4830)
  t296 = extract<31:24>(v4830)
  t297 = extract<23:16>(v4830)
  t298 = extract<15:8>(v4830)
  t299 = extract<63:56>(v4843)
  t300 = extract<55:48>(v4843)
  t301 = extract<47:40>(v4843)
  t302 = extract<39:32>(v4843)
  t303 = extract<31:24>(v4843)
  t304 = extract<23:16>(v4843)
  t305 = extract<15:8>(v4843)
  t306 = extract<63:56>(v4856)
  t307 = extract<55:48>(v4856)
  t308 = extract<47:40>(v4856)
  t309 = extract<39:32>(v4856)
  t310 = extract<31:24>(v4856)
  t311 = extract<23:16>(v4856)
  t312 = extract<15:8>(v4856)
  t313 = extract<63:56>(v4869)
  t314 = extract<55:48>(v4869)
  t315 = extract<47:40>(v4869)
  t316 = extract<39:32>(v4869)
  t317 = extract<31:24>(v4869)
  t318 = extract<23:16>(v4869)
  t319 = extract<15:8>(v4869)
  t320 = extract<63:56>(v4882)
  t321 = extract<55:48>(v4882)
  t322 = extract<47:40>(v4882)
  t323 = extract<39:32>(v4882)
  t324 = extract<31:24>(v4882)
  t325 = extract<23:16>(v4882)
  t326 = extract<15:8>(v4882)
  t327 = (v5876 - v5883)
  t328 = extract<63:56>(v6054)
  t329 = extract<55:48>(v6054)
  t330 = extract<47:40>(v6054)
  t331 = extract<39:32>(v6054)
  t332 = extract<31:24>(v6054)
  t333 = extract<23:16>(v6054)
  t334 = extract<15:8>(v6054)
  t335 = extract<63:56>(v6229)
  t336 = extract<55:48>(v6229)
  t337 = extract<47:40>(v6229)
  t338 = extract<39:32>(v6229)
  t339 = extract<31:24>(v6229)
  t340 = extract<23:16>(v6229)
  t341 = extract<15:8>(v6229)
  t342 = extract<31:0>(v6374)
  t343 = extract<63:56>(v6443)
  t344 = extract<55:48>(v6443)
  t345 = extract<47:40>(v6443)
  t346 = extract<39:32>(v6443)
  t347 = extract<31:24>(v6443)
  t348 = extract<23:16>(v6443)
  t349 = extract<15:8>(v6443)
  t350 = (v6464 & 0x1fffffff)
  t351 = (v6384 & 0x1fffffff)
  t352 = extract<31:0>(v6501)
  t353 = (v6508 & 0x1fffffff)
  t354 = -(v6475)
  t355 = (v6519 & 0x1fffffff)
  t356 = -(extract<31:0>(v6562))
  t357 = (0x1fffffff & v6590)
  t358 = (v6599 - v6574)
  t359 = extract<63:56>(v6695)
  t360 = extract<55:48>(v6695)
  t361 = extract<47:40>(v6695)
  t362 = extract<39:32>(v6695)
  t363 = extract<31:24>(v6695)
  t364 = extract<23:16>(v6695)
  t365 = extract<15:8>(v6695)
  t366 = extract<63:56>(v6708)
  t367 = extract<55:48>(v6708)
  t368 = extract<47:40>(v6708)
  t369 = extract<39:32>(v6708)
  t370 = extract<31:24>(v6708)
  t371 = extract<23:16>(v6708)
  t372 = extract<15:8>(v6708)
  t373 = extract<63:56>(v6721)
  t374 = extract<55:48>(v6721)
  t375 = extract<47:40>(v6721)
  t376 = extract<39:32>(v6721)
  t377 = extract<31:24>(v6721)
  t378 = extract<23:16>(v6721)
  t379 = extract<15:8>(v6721)
  t380 = extract<63:56>(v6362)
  t381 = extract<55:48>(v6362)
  t382 = extract<47:40>(v6362)
  t383 = extract<39:32>(v6362)
  t384 = extract<31:24>(v6362)
  t385 = extract<23:16>(v6362)
  t386 = extract<15:8>(v6362)
  t387 = (v6522 + extract<31:0>(v6562))
  t388 = -(v6758)
  t389 = (v6767 & 0x1fffffff)
  t390 = (extract<7:0>(v6628) - ((((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6781 == 1) ? 0x1 : 0x0)) | (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6628)))
  t391 = zext<?>(v6840)
  t392 = extract<63:56>(v6874)
  t393 = extract<55:48>(v6874)
  t394 = extract<47:40>(v6874)
  t395 = extract<39:32>(v6874)
  t396 = extract<31:24>(v6874)
  t397 = extract<23:16>(v6874)
  t398 = extract<15:8>(v6874)
  t399 = extract<63:56>(v7054)
  t400 = extract<55:48>(v7054)
  t401 = extract<47:40>(v7054)
  t402 = extract<39:32>(v7054)
  t403 = extract<31:24>(v7054)
  t404 = extract<23:16>(v7054)
  t405 = extract<15:8>(v7054)
  t406 = extract<63:56>(v7105)
  t407 = extract<55:48>(v7105)
  t408 = extract<47:40>(v7105)
  t409 = extract<39:32>(v7105)
  t410 = extract<31:24>(v7105)
  t411 = extract<23:16>(v7105)
  t412 = extract<15:8>(v7105)
  t413 = extract<63:56>(v7230)
  t414 = extract<55:48>(v7230)
  t415 = extract<47:40>(v7230)
  t416 = extract<39:32>(v7230)
  t417 = extract<31:24>(v7230)
  t418 = extract<23:16>(v7230)
  t419 = extract<15:8>(v7230)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d6bec0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141486d39: mov rbp, rsp
    rbp = v2770;

    // 0x141486d43: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141486d4b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141486d67: mov rcx, rax
    rcx = v2805;

    // 0x141486d74: mov rdx, rcx
    rdx = v2809;

    // 0x141486daf: mov r11, r10
    r11 = v2884;

    // 0x141486dc8: mov r10, r8
    r10 = v2865;

    // 0x141486dce: imul rsi, rdx
    rsi = v2840;

    // 0x141486df9: imul rsi, rdx
    rsi = v2965;

    // 0x141486e27: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141486e32: mov rdi, rax
    rdi = v3034;

    // 0x141486e4d: add r15, rdx
    r15 = v3006;

    // 0x141486e85: sub rdx, rdi
    rdx = v3136;

    // 0x141486e98: add r15, rdi
    r15 = v3162;

    // 0x141486ea3: add r15, r8
    r15 = v3170;

    // 0x141486ec7: add r8, rdx
    r8 = v3203;

    // 0x141486ef8: mov rbx, r9
    rbx = v2794;

    // 0x141486f02: sub rax, rdx
    rax = v3293;

    // 0x141486f15: add r8, rdx
    r8 = v3319;

    // 0x141486f18: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141486f24: add r8, rdi
    r8 = v3327;

    // 0x141486f30: mov r11, rsi
    r11 = v3335;

    // 0x141486f36: mov r14, rsi
    r14 = v3335;

    // 0x141486f47: mov r9, r8
    r9 = v3387;

    // 0x141486f55: add r9, rdi
    r9 = v3400;

    // 0x141486f5f: mov rax, r10
    rax = v3412;

    // 0x141486f66: add rax, r9
    rax = v3404;

    // 0x141486f87: mov r12, rax
    r12 = v3425;

    // 0x141486f8d: add rax, rdx
    rax = v3449;

    // 0x141486f90: add r12, r12
    r12 = v3464;

    // 0x141486f93: mov rdx, rax
    rdx = v3471;

    // 0x141486f96: sub rdx, r12
    rdx = v3487;

    // 0x141486fa3: mov r13, rax
    r13 = v3471;

    // 0x141486fd6: mov r11, rsi
    r11 = v3335;

    // 0x141486fea: mov r10, rcx
    r10 = v3442;

    // 0x141487034: mov r11, r10
    r11 = v3731;

    // 0x14148705b: mov r9, qword ptr [rbp - 0x60]
    r9 = v2673;

    // 0x141487063: mov rax, r14
    rax = v3777;

    // 0x14148706e: mov rdi, rsi
    rdi = v3335;

    // 0x141487080: add rdi, rax
    rdi = v3788;

    // 0x141487092: mov rdx, r14
    rdx = v3777;

    // 0x14148709e: mov r8, rdi
    r8 = v3816;

    // 0x1414870a9: add rdi, rax
    rdi = v3846;

    // 0x1414870af: mov rdx, qword ptr [r9 + 0x88]
    rdx = v2058;

    // 0x1414870bc: add r9, r9
    r9 = v3887;

    // 0x1414870bf: lea rax, [rdi + rdx]
    rax = v3883;

    // 0x1414870c3: mov r13, rdx
    r13 = v3883;

    // 0x1414870c6: mov rdx, rax
    rdx = v3902;

    // 0x1414870c9: sub rax, r9
    rax = v3902;

    // 0x1414870d0: mov r12, rdi
    r12 = v3867;

    // 0x1414870da: mov r8, r13
    r8 = v3904;

    // 0x1414870dd: shr r8, 0x20
    r8 = t1;

    // 0x1414870e1: mov r9, rdi
    r9 = v3867;

    // 0x1414870f8: and rdx, r8
    rdx = t2;

    // 0x1414870fb: mov r10, r13
    r10 = v3904;

    // 0x1414870fe: shr r10, 0x21
    r10 = t3;

    // 0x141487105: adc r12d, r10d
    r12 = t4;

    // 0x141487108: and rax, r8
    rax = t5;

    // 0x14148710e: sbb r12d, edi
    r12 = t4;

    // 0x141487111: shl r12, 0x21
    r12 = t6;

    // 0x141487115: or r12, rax
    r12 = t7;

    // 0x14148711f: sub r12, r11
    r12 = t8;

    // 0x141487129: sub r12, rcx
    r12 = v4054;

    // 0x141487131: add r12, rcx
    r12 = v3824;

    // 0x141487134: add r12, r11
    r12 = v3738;

    // 0x141487141: mov rdi, r13
    rdi = v3904;

    // 0x141487144: xor rdi, rax
    rdi = t9;

    // 0x141487147: imul rdi, rax
    rdi = t10;

    // 0x14148714b: mov rcx, rdi
    rcx = v4112;

    // 0x14148714e: shr rcx, 0x3c
    rcx = t11;

    // 0x141487152: mov rdx, rdi
    rdx = v4112;

    // 0x141487155: shr rdx, 0x20
    rdx = t12;

    // 0x141487159: shr rdx, cl
    rdx = t13;

    // 0x141487166: mov r9, r13
    r9 = v3904;

    // 0x141487169: xor r9, r8
    r9 = t14;

    // 0x14148716c: imul r9, r8
    r9 = t15;

    // 0x141487170: mov rcx, r9
    rcx = v4152;

    // 0x141487173: shr rcx, 0x3c
    rcx = t16;

    // 0x141487177: mov rsi, r9
    rsi = v4152;

    // 0x14148717a: shr rsi, 0x20
    rsi = t17;

    // 0x14148717e: shr rsi, cl
    rsi = t18;

    // 0x141487181: xor rdx, rdi
    rdx = t19;

    // 0x141487184: imul rdx, rax
    rdx = t20;

    // 0x141487188: xor rsi, r9
    rsi = t21;

    // 0x14148718b: imul rsi, r8
    rsi = t22;

    // 0x141487199: mov r8, r13
    r8 = v3904;

    // 0x14148719c: xor r8, rdi
    r8 = t23;

    // 0x14148719f: imul r8, rdi
    r8 = t24;

    // 0x1414871a3: mov rcx, r8
    rcx = v4214;

    // 0x1414871a6: shr rcx, 0x3c
    rcx = t25;

    // 0x1414871aa: mov rax, r8
    rax = v4214;

    // 0x1414871ad: shr rax, 0x20
    rax = t26;

    // 0x1414871b1: shr rax, cl
    rax = t27;

    // 0x1414871b4: xor rax, r8
    rax = t28;

    // 0x1414871b7: imul rax, rdi
    rax = t29;

    // 0x1414871bb: xor rax, rdx
    rax = t30;

    // 0x1414871c8: mov r8, r13
    r8 = v3904;

    // 0x1414871d2: xor r8, rdi
    r8 = t31;

    // 0x1414871d5: imul r8, rdi
    r8 = t32;

    // 0x1414871d9: mov rcx, r8
    rcx = v4283;

    // 0x1414871dc: shr rcx, 0x3c
    rcx = t33;

    // 0x1414871e0: mov r9, r8
    r9 = v4283;

    // 0x1414871e3: shr r9, 0x20
    r9 = t34;

    // 0x1414871e7: shr r9, cl
    r9 = t35;

    // 0x1414871f4: xor rcx, rax
    rcx = t36;

    // 0x1414871f7: xor r9, r8
    r9 = t37;

    // 0x1414871fa: imul r9, rdi
    r9 = t38;

    // 0x1414871fe: xor r9, rdx
    r9 = t39;

    // 0x14148720b: xor r8, r9
    r8 = t40;

    // 0x14148720e: xor rsi, rdx
    rsi = t41;

    // 0x141487222: add rbx, rsi
    rbx = t42;

    // 0x141487227: or r8, rcx
    r8 = t43;

    // 0x14148722a: sete dil
    rdi = t44;

    // 0x141487238: mov r9, r13
    r9 = v3904;

    // 0x14148723b: xor r9, r8
    r9 = t45;

    // 0x14148723e: imul r9, r8
    r9 = t46;

    // 0x141487242: mov rcx, r9
    rcx = v4403;

    // 0x141487245: shr rcx, 0x3c
    rcx = t47;

    // 0x141487249: mov r10, r9
    r10 = v4403;

    // 0x14148724c: shr r10, 0x20
    r10 = t48;

    // 0x141487250: shr r10, cl
    r10 = t49;

    // 0x141487253: xor r10, r9
    r10 = t50;

    // 0x141487256: imul r10, r8
    r10 = t51;

    // 0x14148725a: xor r10, rdx
    r10 = t52;

    // 0x14148726f: sete cl
    rcx = t53;

    // 0x141487272: and ecx, edi
    rcx = t54;

    // 0x141487274: mov rsi, rcx
    rsi = v4465;

    // 0x141487285: mov r9, r14
    r9 = v3777;

    // 0x14148728f: mov rcx, r9
    rcx = v4496;

    // 0x141487296: mov r8, r9
    r8 = v4496;

    // 0x1414872aa: mov r11, r14
    r11 = v3777;

    // 0x1414872b4: mov rcx, r11
    rcx = v4536;

    // 0x1414872bb: mov rdx, r11
    rdx = v4536;

    // 0x1414872ed: mov r9, r14
    r9 = v3777;

    // 0x1414872f7: mov rcx, r9
    rcx = v4614;

    // 0x1414872fe: mov r10, r9
    r10 = v4614;

    // 0x141487329: mov r10, r14
    r10 = v3777;

    // 0x141487333: mov rcx, r10
    rcx = v4681;

    // 0x14148733a: mov r11, r10
    r11 = v4681;

    // 0x14148735e: imul rbx, rsi
    rbx = t55;

    // 0x141487362: mov rax, qword ptr [rbp - 0x38]
    rax = v3030;

    // 0x141487369: mov r11, qword ptr [rbp - 0x18]
    r11 = v2794;

    // 0x14148737a: sub rdi, rbx
    rdi = t56;

    // 0x14148738f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x141487393: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x14148739a: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x1414873a2: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x1414873aa: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1414873b8: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x1414873c6: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x1414873d1: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x1414873e9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2927;

    // 0x141487402: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2985;

    // 0x14148741f: mov r9, r14
    r9 = v3777;

    // 0x141487429: mov rcx, r9
    rcx = v4942;

    // 0x141487430: mov r10, r9
    r10 = v4942;

    // 0x14148744c: mov rcx, r13
    rcx = v4929;

    // 0x14148745f: add rdi, rbx
    rdi = v4744;

    // 0x141487462: sub r10, rdi
    r10 = t57;

    // 0x14148746f: add rbx, r10
    rbx = t58;

    // 0x141487476: add rbx, rdi
    rbx = v5024;

    // 0x141487483: mov rsi, r14
    rsi = v3777;

    // 0x14148748d: mov rcx, rsi
    rcx = v5073;

    // 0x141487494: mov rax, rsi
    rax = v5073;

    // 0x14148749b: shr rax, cl
    rax = v5088;

    // 0x1414874ab: mov r8, r14
    r8 = v3777;

    // 0x1414874b5: mov rcx, r8
    rcx = v5120;

    // 0x1414874bc: mov rsi, r8
    rsi = v5120;

    // 0x1414874de: mov rdi, r14
    rdi = v3777;

    // 0x1414874e8: mov rcx, rdi
    rcx = v5182;

    // 0x1414874ef: mov r8, rdi
    r8 = v5182;

    // 0x141487506: mov r9, rcx
    r9 = v5213;

    // 0x141487527: mov r15, rcx
    r15 = v5253;

    // 0x14148753b: mov rsi, r14
    rsi = v3777;

    // 0x14148754c: mov rcx, rsi
    rcx = v5295;

    // 0x141487553: mov rdi, rsi
    rdi = v5295;

    // 0x141487574: mov rsi, rcx
    rsi = v5344;

    // 0x14148757e: mov rdi, qword ptr [rbp - 8]
    rdi = v2886;

    // 0x141487587: mov r13, r11
    r13 = v4752;

    // 0x141487594: sub r10, rbx
    r10 = t59;

    // 0x1414875a2: mov rcx, r15
    rcx = v5260;

    // 0x1414875b0: mov r15, rdx
    r15 = v5427;

    // 0x1414875c4: mov rcx, r14
    rcx = v5440;

    // 0x1414875cb: mov r9, r14
    r9 = v5440;

    // 0x1414875df: mov r11, qword ptr [rbp - 0x20]
    r11 = v3341;

    // 0x1414875fc: mov rdx, r9
    rdx = v5513;

    // 0x1414875ff: sub rdx, rbx
    rdx = t60;

    // 0x141487602: sub rdx, r10
    rdx = v5533;

    // 0x14148760f: mov r8, qword ptr [rbp - 0x48]
    r8 = v4869;

    // 0x141487613: mov r9, r8
    r9 = v5551;

    // 0x141487616: xor r9, rsi
    r9 = t61;

    // 0x141487619: imul r9, rsi
    r9 = t62;

    // 0x14148761d: mov rcx, r9
    rcx = v5562;

    // 0x141487620: shr rcx, 0x3c
    rcx = t63;

    // 0x141487624: mov rax, r9
    rax = v5562;

    // 0x141487627: shr rax, 0x20
    rax = t64;

    // 0x14148762b: shr rax, cl
    rax = t65;

    // 0x141487638: add rdi, rdx
    rdi = t66;

    // 0x14148763b: xor rax, r9
    rax = t67;

    // 0x14148763e: imul rax, rsi
    rax = t68;

    // 0x14148764c: mov r9, r8
    r9 = v5551;

    // 0x14148764f: xor r9, rsi
    r9 = t69;

    // 0x141487652: imul r9, rsi
    r9 = t70;

    // 0x141487656: mov rcx, r9
    rcx = v5623;

    // 0x141487659: shr rcx, 0x3c
    rcx = t71;

    // 0x14148765d: mov rdx, r9
    rdx = v5623;

    // 0x141487660: shr rdx, 0x20
    rdx = t72;

    // 0x141487664: shr rdx, cl
    rdx = t73;

    // 0x141487667: xor rdx, r9
    rdx = t74;

    // 0x14148766a: imul rdx, rsi
    rdx = t75;

    // 0x14148766e: xor rdx, rax
    rdx = t76;

    // 0x14148767b: mov r9, r8
    r9 = v5551;

    // 0x14148767e: xor r9, rsi
    r9 = t77;

    // 0x141487681: imul r9, rsi
    r9 = t78;

    // 0x141487685: mov rcx, r9
    rcx = v5681;

    // 0x141487688: shr rcx, 0x3c
    rcx = t79;

    // 0x14148768c: mov r11, r9
    r11 = v5681;

    // 0x14148768f: shr r11, 0x20
    r11 = t80;

    // 0x141487693: shr r11, cl
    r11 = t81;

    // 0x1414876a0: xor rcx, rdx
    rcx = t82;

    // 0x1414876a3: xor r11, r9
    r11 = t83;

    // 0x1414876a6: imul r11, rsi
    r11 = t84;

    // 0x1414876aa: xor r11, rax
    r11 = t85;

    // 0x1414876b7: xor r9, r11
    r9 = t86;

    // 0x1414876be: mov rdx, r13
    rdx = v5375;

    // 0x1414876cb: mov r14, qword ptr [rbp - 0x10]
    r14 = v2911;

    // 0x1414876d6: add rdx, rbx
    rdx = v5054;

    // 0x1414876e3: sub rsi, rdx
    rsi = t87;

    // 0x1414876f2: or r9, rcx
    r9 = t88;

    // 0x1414876f5: sete r11b
    r11 = t89;

    // 0x141487706: mov r14, r8
    r14 = v5551;

    // 0x141487709: xor r14, r9
    r14 = t90;

    // 0x14148770c: imul r14, r9
    r14 = t91;

    // 0x141487710: mov rcx, r14
    rcx = v5836;

    // 0x141487713: shr rcx, 0x3c
    rcx = t92;

    // 0x141487717: mov r15, r14
    r15 = v5836;

    // 0x14148771a: shr r15, 0x20
    r15 = t93;

    // 0x14148771e: shr r15, cl
    r15 = t94;

    // 0x141487721: xor r15, r14
    r15 = t95;

    // 0x141487724: imul r15, r9
    r15 = t96;

    // 0x141487728: xor r15, rax
    r15 = t97;

    // 0x14148773b: sete r9b
    r9 = t98;

    // 0x14148773f: mov r15, r9
    r15 = v5900;

    // 0x14148774c: xor r8, r9
    r8 = t99;

    // 0x14148774f: imul r8, r9
    r8 = t100;

    // 0x141487753: mov rcx, r8
    rcx = v5913;

    // 0x141487756: shr rcx, 0x3c
    rcx = t101;

    // 0x14148775a: mov r13, r8
    r13 = v5913;

    // 0x14148775d: shr r13, 0x20
    r13 = t102;

    // 0x141487761: shr r13, cl
    r13 = t103;

    // 0x14148776b: xor r13, r8
    r13 = t104;

    // 0x14148776e: imul r13, r9
    r13 = t105;

    // 0x141487772: xor r13, rax
    r13 = t106;

    // 0x141487775: mov rax, r13
    rax = v5962;

    // 0x141487778: sub rax, rbx
    rax = t107;

    // 0x14148777b: sub rax, r10
    rax = v5971;

    // 0x14148777e: sub rax, rdi
    rax = v5979;

    // 0x141487781: sub rax, rsi
    rax = v5987;

    // 0x14148778e: add rcx, rax
    rcx = t108;

    // 0x141487791: add rdx, qword ptr [rbp - 0x80]
    rdx = t109;

    // 0x141487795: add rdx, rsi
    rdx = v6013;

    // 0x1414877a2: add rax, rdx
    rax = t110;

    // 0x1414877b0: add rax, rcx
    rax = v6031;

    // 0x1414877b7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4973;

    // 0x1414877bb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4817;

    // 0x1414877bf: sub rdi, rdx
    rdi = v6075;

    // 0x1414877c2: mov rax, qword ptr [rbp - 0x30]
    rax = v4988;

    // 0x1414877c6: or rax, qword ptr [rbp - 0x70]
    rax = v4771;

    // 0x1414877ca: mov r8, rax
    r8 = v6087;

    // 0x1414877d4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x1414877de: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4899;

    // 0x1414877e5: mov rax, rsi
    rax = v6124;

    // 0x1414877eb: mov rcx, r8
    rcx = v6094;

    // 0x1414877ee: or rcx, qword ptr [rbp - 0x78]
    rcx = v4465;

    // 0x1414877f2: imul rcx, rdi
    rcx = t111;

    // 0x1414877f6: sub rax, rdx
    rax = v6128;

    // 0x1414877f9: sub rax, rcx
    rax = t112;

    // 0x141487801: add rax, rcx
    rax = v6144;

    // 0x141487804: sub rdi, rax
    rdi = t113;

    // 0x14148780c: lea rcx, [rax + rdx]
    rcx = v6168;

    // 0x141487810: mov r8, rdx
    r8 = v6073;

    // 0x141487813: add rcx, rdi
    rcx = v6188;

    // 0x141487816: add rdi, rax
    rdi = v6168;

    // 0x141487819: or r15, qword ptr [rbp - 8]
    r15 = v5792;

    // 0x14148781d: mov rax, rdi
    rax = v6200;

    // 0x141487820: neg rax
    rax = t114;

    // 0x141487827: add rax, rcx
    rax = v6192;

    // 0x14148782e: mov r9, qword ptr [rbp - 0x90]
    r9 = v5344;

    // 0x14148783c: mov r11, qword ptr [rbp - 0x58]
    r11 = v4830;

    // 0x141487840: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4869;

    // 0x141487844: sub r11, rdx
    r11 = t115;

    // 0x141487847: mov dil, byte ptr [rbp - 0x40]
    rdi = t116;

    // 0x141487865: mov r9, rdx
    r9 = v6259;

    // 0x141487868: mov rbx, rdx
    rbx = v6259;

    // 0x14148786b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3777;

    // 0x141487872: sub r9, rdx
    r9 = t117;

    // 0x141487879: add r9, rdx
    r9 = v6313;

    // 0x14148787c: mov r10, r8
    r10 = v6190;

    // 0x14148787f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3904;

    // 0x141487886: sub r10, rdx
    r10 = t118;

    // 0x141487894: add r10, rdx
    r10 = v6337;

    // 0x141487897: mov r12, rsi
    r12 = v6124;

    // 0x14148789d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4856;

    // 0x1414878a4: or edx, r14d
    rdx = t119;

    // 0x1414878a7: add esi, r14d
    rsi = t120;

    // 0x1414878aa: mov r8d, esi
    r8 = t120;

    // 0x1414878b7: or rcx, r15
    rcx = v6417;

    // 0x1414878be: mov rax, r11
    rax = v6261;

    // 0x1414878c1: imul rax, rcx
    rax = v6437;

    // 0x1414878c5: add rax, rbx
    rax = t121;

    // 0x1414878d1: mov ebx, r14d
    rbx = t122;

    // 0x1414878d4: and ebx, edx
    rbx = t123;

    // 0x1414878d6: and r8d, edx
    r8 = t124;

    // 0x1414878db: mov r15, r12
    r15 = v6370;

    // 0x1414878e2: mov rcx, r14
    rcx = v6374;

    // 0x1414878e5: shr rcx, 0x1d
    rcx = t125;

    // 0x1414878e9: mov r11d, ecx
    r11 = t126;

    // 0x1414878ec: and r11d, edx
    r11 = t127;

    // 0x1414878ef: lea eax, [r15 + rcx]
    rax = t128;

    // 0x1414878f3: or ecx, r15d
    rcx = t129;

    // 0x141487904: seta bl
    rbx = t130;

    // 0x141487907: add eax, edi
    rax = t128;

    // 0x141487909: mov r8d, eax
    r8 = t128;

    // 0x14148790c: and r8d, edx
    r8 = t131;

    // 0x141487911: sub eax, ebx
    rax = t132;

    // 0x141487913: and edx, eax
    rdx = t133;

    // 0x141487915: shl rax, 0x1d
    rax = t134;

    // 0x141487919: or rsi, rax
    rsi = v6607;

    // 0x141487920: shr r14, 0x3a
    r14 = t135;

    // 0x141487927: or al, r14b
    rax = t136;

    // 0x14148792d: seta r11b
    r11 = t137;

    // 0x141487948: mov r11, qword ptr [rbp - 0x60]
    r11 = v2673;

    // 0x14148794c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6054;

    // 0x141487953: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6229;

    // 0x14148795b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6443;

    // 0x14148796e: seta dl
    rdx = t138;

    // 0x141487971: add ecx, ebx
    rcx = t139;

    // 0x141487973: neg ecx
    rcx = t140;

    // 0x14148797b: sete cl
    rcx = t141;

    // 0x14148797e: add r12b, r14b
    r12 = t136;

    // 0x141487981: add r12b, dil
    r12 = t136;

    // 0x141487984: and bl, cl
    rbx = t142;

    // 0x141487986: or bl, dl
    rbx = t143;

    // 0x141487988: add bl, al
    rbx = t144;

    // 0x14148798a: sub r12b, bl
    r12 = t145;

    // 0x141487997: and rax, rsi
    rax = t146;

    // 0x14148799a: movzx ecx, r12b
    rcx = t147;

    // 0x14148799e: shl rcx, 0x3a
    rcx = t148;

    // 0x1414879a2: or rax, rcx
    rax = t149;

    // 0x1414879a5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4843;

    // 0x1414879ac: sub rcx, rax
    rcx = t150;

    // 0x1414879af: mov r12, qword ptr [rbp - 0x40]
    r12 = v6419;

    // 0x1414879b3: imul rcx, r12
    rcx = v6860;

    // 0x1414879b7: add rcx, rax
    rcx = t151;

    // 0x1414879cb: mov r10, qword ptr [rbp - 0x78]
    r10 = v4465;

    // 0x1414879cf: imul rsi, r10
    rsi = t152;

    // 0x1414879dd: add rdx, rsi
    rdx = t153;

    // 0x1414879e0: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4771;

    // 0x1414879e8: sub rsi, rdx
    rsi = v6897;

    // 0x1414879f5: add rdi, rsi
    rdi = t154;

    // 0x1414879fd: sub rsi, rdi
    rsi = v6917;

    // 0x141487a0a: add r9, rsi
    r9 = t155;

    // 0x141487a0d: mov rax, qword ptr [rbp - 0x28]
    rax = v5387;

    // 0x141487a15: mov r15, qword ptr [rbp - 0x20]
    r15 = v5484;

    // 0x141487a19: or rax, r15
    rax = v6963;

    // 0x141487a1c: or rax, qword ptr [rbp - 0xb8]
    rax = v6087;

    // 0x141487a23: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3335;

    // 0x141487a2a: mov r8, qword ptr [rbp - 0x100]
    r8 = v3738;

    // 0x141487a38: add r8, rcx
    r8 = v6981;

    // 0x141487a3b: mov rax, qword ptr [rbp - 0x108]
    rax = v4054;

    // 0x141487a42: sub rax, rcx
    rax = v7003;

    // 0x141487a45: mov r14, qword ptr [rbp - 0x98]
    r14 = v6208;

    // 0x141487a50: add rax, r8
    rax = v6995;

    // 0x141487a5a: mov rax, qword ptr [rbp - 0x48]
    rax = v4869;

    // 0x141487a5e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4973;

    // 0x141487a62: sub rax, rcx
    rax = v7038;

    // 0x141487a65: imul rax, r12
    rax = v7042;

    // 0x141487a69: add rax, rcx
    rax = v7050;

    // 0x141487a73: mov r8, qword ptr [rbp - 0x18]
    r8 = v6282;

    // 0x141487a77: or r8, r15
    r8 = v7073;

    // 0x141487a7a: or r8, r14
    r8 = v7075;

    // 0x141487a7d: mov rax, qword ptr [rbp - 0xf0]
    rax = v4882;

    // 0x141487a84: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4916;

    // 0x141487a8b: sub rax, rcx
    rax = v7089;

    // 0x141487a8e: imul r8, rax
    r8 = v7093;

    // 0x141487a92: add r8, rcx
    r8 = v7101;

    // 0x141487aa6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4348;

    // 0x141487aad: sub rax, rcx
    rax = t156;

    // 0x141487ab4: add rax, rcx
    rax = v7126;

    // 0x141487ab7: mov r8, qword ptr [rbp - 0x38]
    r8 = v5513;

    // 0x141487abb: sub r8, rax
    r8 = t157;

    // 0x141487ac8: add rcx, r8
    rcx = t158;

    // 0x141487acf: sub r13, rax
    r13 = t159;

    // 0x141487ad2: sub r13, rcx
    r13 = v7172;

    // 0x141487adf: add r8, r13
    r8 = t160;

    // 0x141487ae2: add rax, qword ptr [rbp - 0x80]
    rax = t161;

    // 0x141487ae6: add rax, rcx
    rax = v7198;

    // 0x141487af3: add rcx, rax
    rcx = t162;

    // 0x141487af6: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5944;

    // 0x141487b01: add rcx, r8
    rcx = v7216;

    // 0x141487b15: imul rax, r10
    rax = t163;

    // 0x141487b19: sub rsi, r9
    rsi = v6939;

    // 0x141487b26: add rcx, rsi
    rcx = t164;

    // 0x141487b2d: sub rsi, rcx
    rsi = v7255;

    // 0x141487b3a: add r8, rsi
    r8 = t165;

    // 0x141487b42: sub rsi, r8
    rsi = v7277;

    // 0x141487b4f: add r10, rsi
    r10 = t166;

    // 0x141487b56: add rax, qword ptr [rbp - 0x88]
    rax = t167;

    // 0x141487b5d: add rax, rdx
    rax = v7321;

    // 0x141487b60: add rax, rdi
    rax = v7329;

    // 0x141487b63: add rax, r9
    rax = v7337;

    // 0x141487b66: add rax, rcx
    rax = v7345;

    // 0x141487b69: add rax, r8
    rax = v7353;

    // 0x141487b6c: add rax, r10
    rax = v7361;

    // 0x141487b79: add rcx, rax
    rcx = t168;

    // 0x141487b7c: add rcx, qword ptr [rbp - 0x10]
    rcx = t169;

    // 0x141487b80: mov r12, r11
    r12 = v6693;

    // 0x141487b8a: pop rbp
    rbp = v2057;

    // 0x14049f3c3: mov rsp, r12
    rsp = v7395;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6708;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6721;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6327;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6362;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6874;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7019;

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
    rbx = v7054;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7105;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049f3d3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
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
    *(uint8_t*)0x7fff001fee77 = t177;
    *(uint8_t*)0x7fff001fee76 = t178;
    *(uint8_t*)0x7fff001fee75 = t179;
    *(uint8_t*)0x7fff001fee74 = t180;
    *(uint8_t*)0x7fff001fee73 = t181;
    *(uint8_t*)0x7fff001fee72 = t182;
    *(uint8_t*)0x7fff001fee71 = t183;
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
    *(uint8_t*)0x7fff001fee97 = t184;
    *(uint8_t*)0x7fff001fee96 = t185;
    *(uint8_t*)0x7fff001fee95 = t186;
    *(uint8_t*)0x7fff001fee94 = t187;
    *(uint8_t*)0x7fff001fee93 = t188;
    *(uint8_t*)0x7fff001fee92 = t189;
    *(uint8_t*)0x7fff001fee91 = t190;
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
    *(uint8_t*)0x7fff001feecf = t191;
    *(uint8_t*)0x7fff001feece = t192;
    *(uint8_t*)0x7fff001feecd = t193;
    *(uint8_t*)0x7fff001feecc = t194;
    *(uint8_t*)0x7fff001feecb = t195;
    *(uint8_t*)0x7fff001feeca = t196;
    *(uint8_t*)0x7fff001feec9 = t197;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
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
    *(uint8_t*)0x7fff001fef2f = t205;
    *(uint8_t*)0x7fff001fef2e = t206;
    *(uint8_t*)0x7fff001fef2d = t207;
    *(uint8_t*)0x7fff001fef2c = t208;
    *(uint8_t*)0x7fff001fef2b = t209;
    *(uint8_t*)0x7fff001fef2a = t210;
    *(uint8_t*)0x7fff001fef29 = t211;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t212;
    *(uint8_t*)0x7fff001fef3e = t213;
    *(uint8_t*)0x7fff001fef3d = t214;
    *(uint8_t*)0x7fff001fef3c = t215;
    *(uint8_t*)0x7fff001fef3b = t216;
    *(uint8_t*)0x7fff001fef3a = t217;
    *(uint8_t*)0x7fff001fef39 = t218;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t219;
    *(uint8_t*)0x7fff001fef46 = t220;
    *(uint8_t*)0x7fff001fef45 = t221;
    *(uint8_t*)0x7fff001fef44 = t222;
    *(uint8_t*)0x7fff001fef43 = t223;
    *(uint8_t*)0x7fff001fef42 = t224;
    *(uint8_t*)0x7fff001fef41 = t225;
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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef97 = t233;
    *(uint8_t*)0x7fff001fef96 = t234;
    *(uint8_t*)0x7fff001fef95 = t235;
    *(uint8_t*)0x7fff001fef94 = t236;
    *(uint8_t*)0x7fff001fef93 = t237;
    *(uint8_t*)0x7fff001fef92 = t238;
    *(uint8_t*)0x7fff001fef91 = t239;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t240;
    *(uint8_t*)0x7fff001fef9e = t241;
    *(uint8_t*)0x7fff001fef9d = t242;
    *(uint8_t*)0x7fff001fef9c = t243;
    *(uint8_t*)0x7fff001fef9b = t244;
    *(uint8_t*)0x7fff001fef9a = t245;
    *(uint8_t*)0x7fff001fef99 = t246;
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
    *(uint8_t*)0x7fff001fefb7 = t247;
    *(uint8_t*)0x7fff001fefb6 = t248;
    *(uint8_t*)0x7fff001fefb5 = t249;
    *(uint8_t*)0x7fff001fefb4 = t250;
    *(uint8_t*)0x7fff001fefb3 = t251;
    *(uint8_t*)0x7fff001fefb2 = t252;
    *(uint8_t*)0x7fff001fefb1 = t253;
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

    // 0x1404824b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d6bed1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d6bee2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141486d38: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141486d6d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141486d94: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x4cb4320bd7f561d4;

    // 0x141486da8: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xa7d0257b074b022e;

    // 0x141486dbc: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xa7d0257b074b022d;

    // 0x141486dd8: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2927;

    // 0x141486e03: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2985;

    // 0x141486e20: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd58335086df9d348;

    // 0x141486e49: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3030;

    // 0x141486e6d: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2886;

    // 0x141486e9b: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x141486efb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x141486f27: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3341;

    // 0x141486f83: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x141486fb3: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x141486ff4: cmp rdi, r9
    *(bytes<0>*)<sym> = v3400;

    // 0x141486ffb: cmp rcx, r9
    *(bytes<0>*)<sym> = v3442;

    // 0x14148701b: cmp eax, 0x6e1bdd51
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487071: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3335;

    // 0x141487102: cmp rdx, r9
    *(bytes<0>*)<sym> = v3973;

    // 0x141487105: adc r12d, r10d
    *(bytes<0>*)<sym> = t254;

    // 0x14148710b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487118: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xbb;
    *(uint8_t*)0x7fff001fed36 = 0x7b;
    *(uint8_t*)0x7fff001fed35 = 0xa0;
    *(uint8_t*)0x7fff001fed34 = 0xad;
    *(uint8_t*)0x7fff001fed33 = 0xc3;
    *(uint8_t*)0x7fff001fed32 = 0x7b;
    *(uint8_t*)0x7fff001fed31 = 0xaa;
    *(uint64_t*)0x7fff001fed30 = v3738;

    // 0x141487122: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t255;
    *(uint8_t*)0x7fff001fed2e = t256;
    *(uint8_t*)0x7fff001fed2d = t257;
    *(uint8_t*)0x7fff001fed2c = t258;
    *(uint8_t*)0x7fff001fed2b = t259;
    *(uint8_t*)0x7fff001fed2a = t260;
    *(uint8_t*)0x7fff001fed29 = t261;
    *(uint64_t*)0x7fff001fed28 = v4054;

    // 0x1414871cb: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t262;
    *(uint8_t*)0x7fff001fed56 = t263;
    *(uint8_t*)0x7fff001fed55 = t264;
    *(uint8_t*)0x7fff001fed54 = t265;
    *(uint8_t*)0x7fff001fed53 = t266;
    *(uint8_t*)0x7fff001fed52 = t267;
    *(uint8_t*)0x7fff001fed51 = t268;
    *(uint64_t*)0x7fff001fed50 = v3904;

    // 0x141487211: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t269;
    *(uint8_t*)0x7fff001fed3e = t270;
    *(uint8_t*)0x7fff001fed3d = t271;
    *(uint8_t*)0x7fff001fed3c = t272;
    *(uint8_t*)0x7fff001fed3b = t273;
    *(uint8_t*)0x7fff001fed3a = t274;
    *(uint8_t*)0x7fff001fed39 = t275;
    *(uint64_t*)0x7fff001fed38 = v4348;

    // 0x141487267: cmp r10, rcx
    *(bytes<0>*)<sym> = t276;

    // 0x141487272: and ecx, edi
    *(bytes<0>*)<sym> = t277;

    // 0x141487277: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t278;
    *(uint8_t*)0x7fff001fedbe = t279;
    *(uint8_t*)0x7fff001fedbd = t280;
    *(uint8_t*)0x7fff001fedbc = t281;
    *(uint8_t*)0x7fff001fedbb = t282;
    *(uint8_t*)0x7fff001fedba = t283;
    *(uint8_t*)0x7fff001fedb9 = t284;
    *(uint64_t*)0x7fff001fedb8 = v4465;

    // 0x141487381: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4771;

    // 0x141487396: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x69;
    *(uint8_t*)0x7fff001fedb6 = 0x63;
    *(uint8_t*)0x7fff001fedb5 = 0x2f;
    *(uint8_t*)0x7fff001fedb4 = 0x4b;
    *(uint8_t*)0x7fff001fedb3 = 0xe2;
    *(uint8_t*)0x7fff001fedb2 = 0x90;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v4804;

    // 0x14148739e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t285;
    *(uint8_t*)0x7fff001fede6 = t286;
    *(uint8_t*)0x7fff001fede5 = t287;
    *(uint8_t*)0x7fff001fede4 = t288;
    *(uint8_t*)0x7fff001fede3 = t289;
    *(uint8_t*)0x7fff001fede2 = t290;
    *(uint8_t*)0x7fff001fede1 = t291;
    *(uint64_t*)0x7fff001fede0 = v4817;

    // 0x1414873a6: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t292;
    *(uint8_t*)0x7fff001fedde = t293;
    *(uint8_t*)0x7fff001feddd = t294;
    *(uint8_t*)0x7fff001feddc = t295;
    *(uint8_t*)0x7fff001feddb = t296;
    *(uint8_t*)0x7fff001fedda = t297;
    *(uint8_t*)0x7fff001fedd9 = t298;
    *(uint64_t*)0x7fff001fedd8 = v4830;

    // 0x1414873b1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t299;
    *(uint8_t*)0x7fff001fed5e = t300;
    *(uint8_t*)0x7fff001fed5d = t301;
    *(uint8_t*)0x7fff001fed5c = t302;
    *(uint8_t*)0x7fff001fed5b = t303;
    *(uint8_t*)0x7fff001fed5a = t304;
    *(uint8_t*)0x7fff001fed59 = t305;
    *(uint64_t*)0x7fff001fed58 = v4843;

    // 0x1414873bf: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t306;
    *(uint8_t*)0x7fff001fed66 = t307;
    *(uint8_t*)0x7fff001fed65 = t308;
    *(uint8_t*)0x7fff001fed64 = t309;
    *(uint8_t*)0x7fff001fed63 = t310;
    *(uint8_t*)0x7fff001fed62 = t311;
    *(uint8_t*)0x7fff001fed61 = t312;
    *(uint64_t*)0x7fff001fed60 = v4856;

    // 0x1414873cd: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t313;
    *(uint8_t*)0x7fff001fedee = t314;
    *(uint8_t*)0x7fff001feded = t315;
    *(uint8_t*)0x7fff001fedec = t316;
    *(uint8_t*)0x7fff001fedeb = t317;
    *(uint8_t*)0x7fff001fedea = t318;
    *(uint8_t*)0x7fff001fede9 = t319;
    *(uint64_t*)0x7fff001fede8 = v4869;

    // 0x1414873d8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t320;
    *(uint8_t*)0x7fff001fed46 = t321;
    *(uint8_t*)0x7fff001fed45 = t322;
    *(uint8_t*)0x7fff001fed44 = t323;
    *(uint8_t*)0x7fff001fed43 = t324;
    *(uint8_t*)0x7fff001fed42 = t325;
    *(uint8_t*)0x7fff001fed41 = t326;
    *(uint64_t*)0x7fff001fed40 = v4882;

    // 0x1414873f1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4899;

    // 0x14148740a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4916;

    // 0x141487448: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4973;

    // 0x141487451: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4988;

    // 0x141487509: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x4d;
    *(uint8_t*)0x7fff001fed96 = 0x29;
    *(uint8_t*)0x7fff001fed95 = 0x23;
    *(uint8_t*)0x7fff001fed94 = 0xea;
    *(uint8_t*)0x7fff001fed93 = 0x6e;
    *(uint8_t*)0x7fff001fed92 = 0x83;
    *(uint8_t*)0x7fff001fed91 = 0x10;
    *(uint64_t*)0x7fff001fed90 = v5213;

    // 0x14148752a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xba;
    *(uint8_t*)0x7fff001fed8e = 0x2e;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xcd;
    *(uint8_t*)0x7fff001fed8b = 0xcc;
    *(uint8_t*)0x7fff001fed8a = 0x2d;
    *(uint8_t*)0x7fff001fed89 = 0x94;
    *(uint64_t*)0x7fff001fed88 = v5253;

    // 0x14148753e: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3777;

    // 0x141487577: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x80;
    *(uint8_t*)0x7fff001feda6 = 0xf7;
    *(uint8_t*)0x7fff001feda5 = 0xfa;
    *(uint8_t*)0x7fff001feda4 = 0x65;
    *(uint8_t*)0x7fff001feda3 = 0x2c;
    *(uint8_t*)0x7fff001feda2 = 0x2;
    *(uint8_t*)0x7fff001feda1 = 0xa1;
    *(uint64_t*)0x7fff001feda0 = v5344;

    // 0x14148759a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5387;

    // 0x1414875e3: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0xbb;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0xa0;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0xc3;
    *(uint8_t*)0x7fff001ff00a = 0x7b;
    *(uint8_t*)0x7fff001ff009 = 0xaa;
    *(uint64_t*)0x7fff001ff008 = v4093;

    // 0x1414875ea: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5484;

    // 0x1414875f8: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xc5;
    *(uint8_t*)0x7fff001fedfe = 0xb4;
    *(uint8_t*)0x7fff001fedfd = 0x10;
    *(uint8_t*)0x7fff001fedfc = 0xd9;
    *(uint8_t*)0x7fff001fedfb = 0x86;
    *(uint8_t*)0x7fff001fedfa = 0xeb;
    *(uint8_t*)0x7fff001fedf9 = 0x5a;
    *(uint64_t*)0x7fff001fedf8 = v5513;

    // 0x1414876ea: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5792;

    // 0x141487738: cmp r15, rcx
    *(bytes<0>*)<sym> = t327;

    // 0x1414877a9: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5944;

    // 0x1414877b3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
    *(uint64_t*)0x7fff001fee20 = v6054;

    // 0x1414877cd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6087;

    // 0x14148782a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t335;
    *(uint8_t*)0x7fff001fede6 = t336;
    *(uint8_t*)0x7fff001fede5 = t337;
    *(uint8_t*)0x7fff001fede4 = t338;
    *(uint8_t*)0x7fff001fede3 = t339;
    *(uint8_t*)0x7fff001fede2 = t340;
    *(uint8_t*)0x7fff001fede1 = t341;
    *(uint64_t*)0x7fff001fede0 = v6229;

    // 0x141487857: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6282;

    // 0x14148788d: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6208;

    // 0x1414878a4: or edx, r14d
    *(bytes<0>*)<sym> = t342;

    // 0x1414878a7: add esi, r14d
    *(bytes<0>*)<sym> = t342;

    // 0x1414878ba: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6419;

    // 0x1414878c8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t343;
    *(uint8_t*)0x7fff001fedde = t344;
    *(uint8_t*)0x7fff001feddd = t345;
    *(uint8_t*)0x7fff001feddc = t346;
    *(uint8_t*)0x7fff001feddb = t347;
    *(uint8_t*)0x7fff001fedda = t348;
    *(uint8_t*)0x7fff001fedd9 = t349;
    *(uint64_t*)0x7fff001fedd8 = v6443;

    // 0x1414878d1: mov ebx, r14d
    *(bytes<0>*)<sym> = t342;

    // 0x1414878d4: and ebx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x1414878d6: and r8d, edx
    *(bytes<0>*)<sym> = t351;

    // 0x1414878e9: mov r11d, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x1414878ec: and r11d, edx
    *(bytes<0>*)<sym> = t353;

    // 0x1414878ef: lea eax, [r15 + rcx]
    *(bytes<0>*)<sym> = t352;

    // 0x1414878f3: or ecx, r15d
    *(bytes<0>*)<sym> = t352;

    // 0x1414878f8: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487901: cmp esi, r8d
    *(bytes<0>*)<sym> = t354;

    // 0x14148790c: and r8d, edx
    *(bytes<0>*)<sym> = t355;

    // 0x141487911: sub eax, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x141487913: and edx, eax
    *(bytes<0>*)<sym> = t357;

    // 0x14148792a: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487934: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487945: cmp edx, r8d
    *(bytes<0>*)<sym> = t358;

    // 0x141487950: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t359;
    *(uint8_t*)0x7fff001fee46 = t360;
    *(uint8_t*)0x7fff001fee45 = t361;
    *(uint8_t*)0x7fff001fee44 = t362;
    *(uint8_t*)0x7fff001fee43 = t363;
    *(uint8_t*)0x7fff001fee42 = t364;
    *(uint8_t*)0x7fff001fee41 = t365;
    *(uint64_t*)0x7fff001fee40 = v6695;

    // 0x141487957: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t366;
    *(uint8_t*)0x7fff001fee4e = t367;
    *(uint8_t*)0x7fff001fee4d = t368;
    *(uint8_t*)0x7fff001fee4c = t369;
    *(uint8_t*)0x7fff001fee4b = t370;
    *(uint8_t*)0x7fff001fee4a = t371;
    *(uint8_t*)0x7fff001fee49 = t372;
    *(uint64_t*)0x7fff001fee48 = v6708;

    // 0x14148795f: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t373;
    *(uint8_t*)0x7fff001fee76 = t374;
    *(uint8_t*)0x7fff001fee75 = t375;
    *(uint8_t*)0x7fff001fee74 = t376;
    *(uint8_t*)0x7fff001fee73 = t377;
    *(uint8_t*)0x7fff001fee72 = t378;
    *(uint8_t*)0x7fff001fee71 = t379;
    *(uint64_t*)0x7fff001fee70 = v6721;

    // 0x141487963: mov qword ptr [r11 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6327;

    // 0x141487967: mov qword ptr [r11 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t380;
    *(uint8_t*)0x7fff001feece = t381;
    *(uint8_t*)0x7fff001feecd = t382;
    *(uint8_t*)0x7fff001feecc = t383;
    *(uint8_t*)0x7fff001feecb = t384;
    *(uint8_t*)0x7fff001feeca = t385;
    *(uint8_t*)0x7fff001feec9 = t386;
    *(uint64_t*)0x7fff001feec8 = v6362;

    // 0x141487971: add ecx, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x141487973: neg ecx
    *(bytes<0>*)<sym> = t388;

    // 0x141487975: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t389;

    // 0x14148799a: movzx ecx, r12b
    *(bytes<0>*)<sym> = t390;
    *(bytes<0>*)<sym> = t391;

    // 0x1414879ba: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t392;
    *(uint8_t*)0x7fff001fef2e = t393;
    *(uint8_t*)0x7fff001fef2d = t394;
    *(uint8_t*)0x7fff001fef2c = t395;
    *(uint8_t*)0x7fff001fef2b = t396;
    *(uint8_t*)0x7fff001fef2a = t397;
    *(uint8_t*)0x7fff001fef29 = t398;
    *(uint64_t*)0x7fff001fef28 = v6874;

    // 0x141487a53: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xbb;
    *(uint8_t*)0x7fff001fef36 = 0x7b;
    *(uint8_t*)0x7fff001fef35 = 0xa0;
    *(uint8_t*)0x7fff001fef34 = 0xad;
    *(uint8_t*)0x7fff001fef33 = 0xc3;
    *(uint8_t*)0x7fff001fef32 = 0x7b;
    *(uint8_t*)0x7fff001fef31 = 0xaa;
    *(uint64_t*)0x7fff001fef30 = v7019;

    // 0x141487a6c: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t399;
    *(uint8_t*)0x7fff001fef96 = t400;
    *(uint8_t*)0x7fff001fef95 = t401;
    *(uint8_t*)0x7fff001fef94 = t402;
    *(uint8_t*)0x7fff001fef93 = t403;
    *(uint8_t*)0x7fff001fef92 = t404;
    *(uint8_t*)0x7fff001fef91 = t405;
    *(uint64_t*)0x7fff001fef90 = v7054;

    // 0x141487a95: mov qword ptr [r11 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
    *(uint64_t*)0x7fff001fefb0 = v7105;

    // 0x141487b04: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t413;
    *(uint8_t*)0x7fff001fefde = t414;
    *(uint8_t*)0x7fff001fefdd = t415;
    *(uint8_t*)0x7fff001fefdc = t416;
    *(uint8_t*)0x7fff001fefdb = t417;
    *(uint8_t*)0x7fff001fefda = t418;
    *(uint8_t*)0x7fff001fefd9 = t419;
    *(uint64_t*)0x7fff001fefd8 = v7230;

    // 0x14049f3c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x14049f3cb;

    // 0x14049f3d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x14049f3d7;

    // 0xbb7ba0adc37bc1ce: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = 0x0;
```
