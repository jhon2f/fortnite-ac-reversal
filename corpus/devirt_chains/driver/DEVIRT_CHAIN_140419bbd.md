# Devirtualized pseudocode — chain driver_140419bbd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140419bbd` |
| seed | `0xe0791c6b3e5bcad4` |
| insns_emulated | `3458` |
| expected_insns | `776` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x997ba0c164936a72` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 777 |
| raw mem_writes | 6126 |
| stmts after lifting | 1811 |
| constant-only writes before fold | 1047 |
| constant-only writes after fold  | 1047 |
| byte-stores coalesced | 87 |
| stmts killed by DCE | 516 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0xf5f4a397417984f8
   rcx = 0xab036a24b280b7fe
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x997ba0c164936a74
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3909 ^ v3905)
    t3 = (v3911 * v3905)
    t4 = (v3922 >> 0x3c)
    t5 = (v3931 >> 0x20)
    t6 = (v3933 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
    t7 = (v3949 ^ v3947)
    t8 = (v3951 * v3947)
    t9 = (v3962 >> 0x3c)
   t10 = (v3971 >> 0x20)
   t11 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
   t12 = (v3940 ^ v3918)
   t13 = (v3987 * v3905)
   t14 = (v3980 ^ v3958)
   t15 = (v3998 * v3947)
   t16 = (v3994 ^ v4005)
   t17 = (v4016 + v4009)
   t18 = (v4028 ^ v4026)
   t19 = (v4030 * v4026)
   t20 = (v4041 >> 0x3c)
   t21 = (v4050 >> 0x20)
   t22 = (v4052 >> (zext<64>(extract<7:0>(v4043)) & 0x3f))
   t23 = (v4059 ^ v4037)
   t24 = (v4066 * v4026)
   t25 = (v4073 ^ v4005)
   t26 = (v4084 ^ v4077)
   t27 = (v4095 ^ v4093)
   t28 = (v4097 * v4093)
   t29 = (v4108 >> 0x3c)
   t30 = (v4117 >> 0x20)
   t31 = (v4119 >> (zext<64>(extract<7:0>(v4110)) & 0x3f))
   t32 = (v4126 ^ v4104)
   t33 = (v4133 * v4093)
   t34 = (v4140 ^ v4005)
   t35 = (v4151 ^ v4144)
   t36 = (v4153 | v4086)
   t37 = concat(0x0, ((v4172 == 1) ? 0x1 : 0x0))
   t38 = (v4178 ^ v4176)
   t39 = (v4180 * v4176)
   t40 = (v4191 >> 0x3c)
   t41 = (v4200 >> 0x20)
   t42 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t43 = (v4209 ^ v4187)
   t44 = (v4216 * v4176)
   t45 = (v4223 ^ v4005)
   t46 = concat(0x0, ((v4249 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4310)
   t48 = (v4018 * v4311)
   t49 = (v4509 - v4474)
   t50 = (v4706 - v4698)
   t51 = (v4716 + v4708)
   t52 = (v4752 ^ v4750)
   t53 = (v4754 * v4750)
   t54 = (v4765 >> 0x3c)
   t55 = (v4774 >> 0x20)
   t56 = (v4776 >> (zext<64>(extract<7:0>(v4767)) & 0x3f))
   t57 = (v4790 - v4698)
   t58 = (v4783 ^ v4761)
   t59 = (v4808 * v4750)
   t60 = (v4821 ^ v4819)
   t61 = (v4823 * v4819)
   t62 = (v4834 >> 0x3c)
   t63 = (v4843 >> 0x20)
   t64 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
   t65 = (v4852 ^ v4830)
   t66 = (v4859 * v4819)
   t67 = (v4815 ^ v4866)
   t68 = (v4879 ^ v4877)
   t69 = (v4881 * v4877)
   t70 = (v4892 >> 0x3c)
   t71 = (v4901 >> 0x20)
   t72 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
   t73 = (v4917 ^ v4870)
   t74 = (v4910 ^ v4888)
   t75 = (v4926 * v4877)
   t76 = (v4933 ^ v4866)
   t77 = (v4944 ^ v4937)
   t78 = (v4946 | v4919)
   t79 = concat(extract<63:8>(v5014), ((v5019 == 1) ? 0x1 : 0x0))
   t80 = concat(extract<63:8>(v5014), 0x0)
   t81 = (v5032 ^ v5030)
   t82 = (v5034 * v5030)
   t83 = (v5045 >> 0x3c)
   t84 = (v5054 >> 0x20)
   t85 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
   t86 = (v5063 ^ v5041)
   t87 = (v5070 * v5030)
   t88 = (v5077 ^ v4866)
   t89 = concat(0x0, ((v5103 == 1) ? 0x1 : 0x0))
   t90 = (v5111 ^ v5109)
   t91 = (v5113 * v5109)
   t92 = (v5124 >> 0x3c)
   t93 = (v5133 >> 0x20)
   t94 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
   t95 = (v5142 ^ v5120)
   t96 = (v5169 * v5109)
   t97 = (v5176 ^ v4866)
   t98 = (v5187 - v4698)
   t99 = (v5213 + v5205)
  t100 = (v4698 + v3059)
  t101 = (v5259 & v3907)
  t102 = (v5263 + v5263)
  t103 = (v5278 + v3907)
  t104 = (v5280 - v5270)
  t105 = (v5288 & v5298)
  t106 = (v5307 >> 0x28)
  t107 = (v5316 >> 0x27)
  t108 = zext<?>(v5325)
  t109 = zext<?>(v5343)
  t110 = zext<?>(v5346)
  t111 = (v5290 & v5298)
  t112 = zext<?>(v5370)
  t113 = zext<?>(v5379)
  t114 = (v5380 << 0x28)
  t115 = (v5388 | v5355)
  t116 = (v5404 - v5395)
  t117 = (v5406 * v4311)
  t118 = (v5414 + v5395)
  t119 = (v5426 & v3907)
  t120 = (v5428 + v5428)
  t121 = (v5443 + v3907)
  t122 = (v5445 - v5435)
  t123 = (v5493 & v5491)
  t124 = (v5453 & v5491)
  t125 = (v5261 >> 0x29)
  t126 = zext<?>(v5516)
  t127 = zext<?>(v5532)
  t128 = (v5455 & v5491)
  t129 = zext<?>(v5556)
  t130 = zext<?>(v5565)
  t131 = (v5566 << 0x29)
  t132 = (v5574 | v5541)
  t133 = (v5588 * v5402)
  t134 = (v5581 >> 0x3a)
  t135 = (v5594 - v5418)
  t136 = (v5590 - v5418)
  t137 = (v5673 * v5675)
  t138 = (v5724 * v5726)
  t139 = (0x37257 + (v6094 + v5251))
  t140 = (v6229 + v6237)
  t141 = (v6239 * v4311)
  t142 = zext<?>(v6247)
  t143 = zext<?>(v6250)
  t144 = (v6251 + v6251)
  t145 = (v6248 - v6258)
  t146 = (v6274 + v6266)
  t147 = (v6284 + v6276)
  t148 = (v6286 | 0x3ff)
  t149 = (v6276 - v6296)
  t150 = (v6294 & v6313)
  t151 = (v6303 & v6313)
  t152 = concat(0x0, (((~(v6338) & ~(v6342)) == 1) ? 0x1 : 0x0))
  t153 = (v6305 & v6313)
  t154 = zext<?>(v6361)
  t155 = (v6362 << 0x29)
  t156 = (v6346 + v6229)
  t157 = (v6377 - v6241)
  t158 = (v6385 + v6370)
  t159 = (v6405 * v6237)
  t160 = (v6407 + v6229)
  t161 = (v6411 - v6241)
  t162 = (v6241 + v6220)
  t163 = (v6451 + v6443)
  t164 = (v5180 - v6488)
  t165 = (v6518 + v6510)
  t166 = (v6661 + v6096)
  t167 = (v6831 * v6829)
  t168 = (v6837 >> 0x20)
  t169 = (v6846 >> 0x3c)
  t170 = (v6839 >> (zext<64>(extract<7:0>(v6848)) & 0x3f))
  t171 = (v6855 ^ v6833)
  t172 = (v6862 * v6829)
  t173 = (v6869 ^ v6827)
  t174 = (v6880 * v6873)
  t175 = (v6886 ^ v6827)
  t176 = (v6888 ^ v6882)
  t177 = (v6902 * v6873)
  t178 = (v6908 ^ v6904)
  t179 = (v6917 * v6873)
  t180 = (v6923 - v6919)
  t181 = extract<63:56>(v2048)
  t182 = extract<55:48>(v2048)
  t183 = extract<47:40>(v2048)
  t184 = extract<39:32>(v2048)
  t185 = extract<31:24>(v2048)
  t186 = extract<23:16>(v2048)
  t187 = extract<15:8>(v2048)
  t188 = extract<63:56>(v2050)
  t189 = extract<55:48>(v2050)
  t190 = extract<47:40>(v2050)
  t191 = extract<39:32>(v2050)
  t192 = extract<31:24>(v2050)
  t193 = extract<23:16>(v2050)
  t194 = extract<15:8>(v2050)
  t195 = extract<63:56>(v2054)
  t196 = extract<55:48>(v2054)
  t197 = extract<47:40>(v2054)
  t198 = extract<39:32>(v2054)
  t199 = extract<31:24>(v2054)
  t200 = extract<23:16>(v2054)
  t201 = extract<15:8>(v2054)
  t202 = extract<63:56>(v2058)
  t203 = extract<55:48>(v2058)
  t204 = extract<47:40>(v2058)
  t205 = extract<39:32>(v2058)
  t206 = extract<31:24>(v2058)
  t207 = extract<23:16>(v2058)
  t208 = extract<15:8>(v2058)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2051)
  t217 = extract<55:48>(v2051)
  t218 = extract<47:40>(v2051)
  t219 = extract<39:32>(v2051)
  t220 = extract<31:24>(v2051)
  t221 = extract<23:16>(v2051)
  t222 = extract<15:8>(v2051)
  t223 = extract<63:56>(v2053)
  t224 = extract<55:48>(v2053)
  t225 = extract<47:40>(v2053)
  t226 = extract<39:32>(v2053)
  t227 = extract<31:24>(v2053)
  t228 = extract<23:16>(v2053)
  t229 = extract<15:8>(v2053)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2057)
  t238 = extract<55:48>(v2057)
  t239 = extract<47:40>(v2057)
  t240 = extract<39:32>(v2057)
  t241 = extract<31:24>(v2057)
  t242 = extract<23:16>(v2057)
  t243 = extract<15:8>(v2057)
  t244 = extract<63:56>(v2403)
  t245 = extract<55:48>(v2403)
  t246 = extract<47:40>(v2403)
  t247 = extract<39:32>(v2403)
  t248 = extract<31:24>(v2403)
  t249 = extract<23:16>(v2403)
  t250 = extract<15:8>(v2403)
  t251 = extract<63:56>(v2059)
  t252 = extract<55:48>(v2059)
  t253 = extract<47:40>(v2059)
  t254 = extract<39:32>(v2059)
  t255 = extract<31:24>(v2059)
  t256 = extract<23:16>(v2059)
  t257 = extract<15:8>(v2059)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v3072)
  t266 = extract<55:48>(v3072)
  t267 = extract<47:40>(v3072)
  t268 = extract<39:32>(v3072)
  t269 = extract<31:24>(v3072)
  t270 = extract<23:16>(v3072)
  t271 = extract<15:8>(v3072)
  t272 = extract<63:56>(v3085)
  t273 = extract<55:48>(v3085)
  t274 = extract<47:40>(v3085)
  t275 = extract<39:32>(v3085)
  t276 = extract<31:24>(v3085)
  t277 = extract<23:16>(v3085)
  t278 = extract<15:8>(v3085)
  t279 = extract<63:56>(v3098)
  t280 = extract<55:48>(v3098)
  t281 = extract<47:40>(v3098)
  t282 = extract<39:32>(v3098)
  t283 = extract<31:24>(v3098)
  t284 = extract<23:16>(v3098)
  t285 = extract<15:8>(v3098)
  t286 = extract<63:56>(v3111)
  t287 = extract<55:48>(v3111)
  t288 = extract<47:40>(v3111)
  t289 = extract<39:32>(v3111)
  t290 = extract<31:24>(v3111)
  t291 = extract<23:16>(v3111)
  t292 = extract<15:8>(v3111)
  t293 = extract<63:56>(v3124)
  t294 = extract<55:48>(v3124)
  t295 = extract<47:40>(v3124)
  t296 = extract<39:32>(v3124)
  t297 = extract<31:24>(v3124)
  t298 = extract<23:16>(v3124)
  t299 = extract<15:8>(v3124)
  t300 = (v4227 - v4234)
  t301 = (extract<31:0>(v4253) & extract<31:0>(v4174))
  t302 = extract<63:56>(v4311)
  t303 = extract<55:48>(v4311)
  t304 = extract<47:40>(v4311)
  t305 = extract<39:32>(v4311)
  t306 = extract<31:24>(v4310)
  t307 = extract<23:16>(v4310)
  t308 = extract<15:8>(v4310)
  t309 = (v5081 - v5088)
  t310 = (extract<31:0>(v5318) & 0xcd1d)
  t311 = (v5300 - v5333)
  t312 = extract<31:0>(v5309)
  t313 = (v5343 + zext<?>(v5337))
  t314 = (v5300 - v5355)
  t315 = (v5346 - (v5325 + zext<?>(v5364)))
  t316 = (v5370 + 0xff80668e)
  t317 = (extract<31:0>(v5309) & 0x7d7feb)
  t318 = (v5502 - v5495)
  t319 = (extract<31:0>(v5509) + zext<?>(v5526))
  t320 = (v5502 - v5541)
  t321 = (v5532 - (v5516 + zext<?>(v5550)))
  t322 = (v5556 + 0x7ebff5)
  t323 = extract<63:56>(v6096)
  t324 = extract<55:48>(v6096)
  t325 = extract<47:40>(v6096)
  t326 = extract<39:32>(v6096)
  t327 = extract<31:24>(v6096)
  t328 = extract<23:16>(v6096)
  t329 = extract<15:8>(v6096)
  t330 = extract<63:56>(v5665)
  t331 = extract<55:48>(v5665)
  t332 = extract<47:40>(v5665)
  t333 = extract<39:32>(v5665)
  t334 = extract<31:24>(v5665)
  t335 = extract<23:16>(v5665)
  t336 = extract<15:8>(v5665)
  t337 = extract<63:56>(v5696)
  t338 = extract<55:48>(v5696)
  t339 = extract<47:40>(v5696)
  t340 = extract<39:32>(v5696)
  t341 = extract<31:24>(v5696)
  t342 = extract<23:16>(v5696)
  t343 = extract<15:8>(v5696)
  t344 = extract<63:56>(v5736)
  t345 = extract<55:48>(v5736)
  t346 = extract<47:40>(v5736)
  t347 = extract<39:32>(v5736)
  t348 = extract<31:24>(v5736)
  t349 = extract<23:16>(v5736)
  t350 = extract<15:8>(v5736)
  t351 = extract<31:0>(v6245)
  t352 = (extract<31:0>(v6245) & 0xf1270d22)
  t353 = (v6315 - v6322)
  t354 = (v6322 - v6346)
  t355 = (extract<31:0>(v6344) - zext<?>(v6355))
  t356 = extract<63:56>(v6467)
  t357 = extract<55:48>(v6467)
  t358 = extract<47:40>(v6467)
  t359 = extract<39:32>(v6467)
  t360 = extract<31:24>(v6467)
  t361 = extract<23:16>(v6467)
  t362 = extract<15:8>(v6467)
  t363 = extract<63:56>(v6723)
  t364 = extract<55:48>(v6723)
  t365 = extract<47:40>(v6723)
  t366 = extract<39:32>(v6723)
  t367 = extract<31:24>(v6723)
  t368 = extract<23:16>(v6723)
  t369 = extract<15:8>(v6723)
  t370 = extract<63:56>(v6755)
  t371 = extract<55:48>(v6755)
  t372 = extract<47:40>(v6755)
  t373 = extract<39:32>(v6755)
  t374 = extract<31:24>(v6755)
  t375 = extract<23:16>(v6755)
  t376 = extract<15:8>(v6755)
  t377 = extract<63:56>(v6753)
  t378 = extract<55:48>(v6753)
  t379 = extract<47:40>(v6753)
  t380 = extract<39:32>(v6753)
  t381 = extract<31:24>(v6753)
  t382 = extract<23:16>(v6753)
  t383 = extract<15:8>(v6753)
  t384 = extract<7:0>(v6919)
  t385 = (0x2 * extract<7:0>(v6919))
  t386 = (0x3 * extract<7:0>(v6919))
  t387 = (0x4 * extract<7:0>(v6919))
  t388 = (0x5 * extract<7:0>(v6919))
  t389 = (0x6 * extract<7:0>(v6919))
  t390 = (0x7 * extract<7:0>(v6919))
  t391 = (0x8 * extract<7:0>(v6919))
  t392 = (0x9 * extract<7:0>(v6919))
  t393 = (0xa * extract<7:0>(v6919))
  t394 = (0xb * extract<7:0>(v6919))
  t395 = (0xc * extract<7:0>(v6919))
  t396 = (0xd * extract<7:0>(v6919))
  t397 = (0xe * extract<7:0>(v6919))
  t398 = (0xf * extract<7:0>(v6919))
  t399 = (0x10 * extract<7:0>(v6919))
  t400 = (0x11 * extract<7:0>(v6919))
  t401 = (0x12 * extract<7:0>(v6919))
  t402 = (0x13 * extract<7:0>(v6919))
  t403 = (0x14 * extract<7:0>(v6919))
  t404 = (0x15 * extract<7:0>(v6919))
  t405 = (0x16 * extract<7:0>(v6919))
  t406 = (0x17 * extract<7:0>(v6919))
  t407 = (0x18 * extract<7:0>(v6919))
  t408 = (0x19 * extract<7:0>(v6919))
  t409 = (0x1a * extract<7:0>(v6919))
  t410 = (0x1b * extract<7:0>(v6919))
  t411 = (0x1c * extract<7:0>(v6919))
  t412 = (0x1d * extract<7:0>(v6919))
  t413 = (0x1e * extract<7:0>(v6919))
  t414 = (0x1f * extract<7:0>(v6919))
  t415 = (0x20 * extract<7:0>(v6919))
  t416 = (0x21 * extract<7:0>(v6919))
  t417 = (0x22 * extract<7:0>(v6919))
  t418 = (0x23 * extract<7:0>(v6919))
  t419 = (0x24 * extract<7:0>(v6919))
  t420 = (0x25 * extract<7:0>(v6919))
  t421 = (0x26 * extract<7:0>(v6919))
  t422 = (0x27 * extract<7:0>(v6919))
  t423 = (0x28 * extract<7:0>(v6919))
  t424 = (0x29 * extract<7:0>(v6919))
  t425 = (0x2a * extract<7:0>(v6919))
  t426 = (0x2b * extract<7:0>(v6919))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140181d65: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14173759c: mov rbp, rsp
    rbp = v2770;

    // 0x1417375a6: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1417375ae: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1417375ba: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1417375d4: mov rax, rcx
    rax = v2820;

    // 0x1417375de: mov rcx, rdi
    rcx = v2829;

    // 0x1417375fd: mov r15, rax
    r15 = v2827;

    // 0x141737612: mov r13, rdx
    r13 = v2887;

    // 0x14173763c: mov rcx, r10
    rcx = v2807;

    // 0x14173763f: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141737647: setb bl
    rbx = t1;

    // 0x141737672: sub r8, r9
    r8 = v3006;

    // 0x141737678: add rsi, r9
    rsi = v3022;

    // 0x14173767b: or bl, r13b
    rbx = t1;

    // 0x141737682: imul r8, r9
    r8 = v3014;

    // 0x141737689: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x141737691: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x14173769a: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1417376a6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1417376b2: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1417376c1: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1417376f2: mov rax, r15
    rax = v2868;

    // 0x1417376fc: sub r10, rdi
    r10 = v3175;

    // 0x1417376ff: imul r10, r9
    r10 = v3183;

    // 0x141737706: add rsi, rdi
    rsi = v3195;

    // 0x141737867: mov r9, rcx
    r9 = v2942;

    // 0x14173786d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2833;

    // 0x1417378a2: add rcx, r8
    rcx = v3757;

    // 0x1417378a5: mov rax, qword ptr [rbp - 0x20]
    rax = v2919;

    // 0x1417378b0: sub rdx, rcx
    rdx = v3783;

    // 0x1417378c4: add rsi, rcx
    rsi = v3809;

    // 0x1417378cc: add rsi, rdi
    rsi = v3817;

    // 0x1417378e9: mov r15, r9
    r15 = v3709;

    // 0x141737911: add rdx, rdi
    rdx = v3885;

    // 0x14173791e: mov r13, qword ptr [rbp - 0x48]
    r13 = v3098;

    // 0x141737922: mov r10, r13
    r10 = v3907;

    // 0x141737925: xor r10, rdi
    r10 = t2;

    // 0x141737928: imul r10, rdi
    r10 = t3;

    // 0x14173792c: mov rcx, r10
    rcx = v3918;

    // 0x14173792f: shr rcx, 0x3c
    rcx = t4;

    // 0x141737933: mov r9, r10
    r9 = v3918;

    // 0x141737936: shr r9, 0x20
    r9 = t5;

    // 0x14173793a: shr r9, cl
    r9 = t6;

    // 0x141737947: mov rbx, r13
    rbx = v3907;

    // 0x14173794a: xor rbx, r11
    rbx = t7;

    // 0x14173794d: imul rbx, r11
    rbx = t8;

    // 0x141737951: mov rcx, rbx
    rcx = v3958;

    // 0x141737954: shr rcx, 0x3c
    rcx = t9;

    // 0x141737958: mov r8, rbx
    r8 = v3958;

    // 0x14173795b: shr r8, 0x20
    r8 = t10;

    // 0x14173795f: shr r8, cl
    r8 = t11;

    // 0x141737962: xor r9, r10
    r9 = t12;

    // 0x141737965: imul r9, rdi
    r9 = t13;

    // 0x141737969: xor r8, rbx
    r8 = t14;

    // 0x14173796c: imul r8, r11
    r8 = t15;

    // 0x141737970: xor r9, r8
    r9 = t16;

    // 0x14173797d: add rdi, r9
    rdi = t17;

    // 0x14173798a: mov r10, r13
    r10 = v3907;

    // 0x14173798d: xor r10, r9
    r10 = t18;

    // 0x141737990: imul r10, r9
    r10 = t19;

    // 0x141737994: mov rcx, r10
    rcx = v4037;

    // 0x141737997: shr rcx, 0x3c
    rcx = t20;

    // 0x14173799b: mov r11, r10
    r11 = v4037;

    // 0x14173799e: shr r11, 0x20
    r11 = t21;

    // 0x1417379a2: shr r11, cl
    r11 = t22;

    // 0x1417379a5: xor r11, r10
    r11 = t23;

    // 0x1417379a8: imul r11, r9
    r11 = t24;

    // 0x1417379ac: xor r11, r8
    r11 = t25;

    // 0x1417379b9: xor r9, r11
    r9 = t26;

    // 0x1417379c6: mov r11, r13
    r11 = v3907;

    // 0x1417379c9: xor r11, r10
    r11 = t27;

    // 0x1417379cc: imul r11, r10
    r11 = t28;

    // 0x1417379d0: mov rcx, r11
    rcx = v4104;

    // 0x1417379d3: shr rcx, 0x3c
    rcx = t29;

    // 0x1417379d7: mov rbx, r11
    rbx = v4104;

    // 0x1417379da: shr rbx, 0x20
    rbx = t30;

    // 0x1417379de: shr rbx, cl
    rbx = t31;

    // 0x1417379e1: xor rbx, r11
    rbx = t32;

    // 0x1417379e4: imul rbx, r10
    rbx = t33;

    // 0x1417379e8: xor rbx, r8
    rbx = t34;

    // 0x1417379f5: xor rcx, rbx
    rcx = t35;

    // 0x1417379fa: or rcx, r9
    rcx = t36;

    // 0x1417379fd: sete bl
    rbx = t37;

    // 0x141737a0a: mov r10, r13
    r10 = v3907;

    // 0x141737a0d: xor r10, r9
    r10 = t38;

    // 0x141737a10: imul r10, r9
    r10 = t39;

    // 0x141737a14: mov rcx, r10
    rcx = v4187;

    // 0x141737a17: shr rcx, 0x3c
    rcx = t40;

    // 0x141737a1b: mov r11, r10
    r11 = v4187;

    // 0x141737a1e: shr r11, 0x20
    r11 = t41;

    // 0x141737a22: shr r11, cl
    r11 = t42;

    // 0x141737a25: xor r11, r10
    r11 = t43;

    // 0x141737a28: imul r11, r9
    r11 = t44;

    // 0x141737a2c: xor r11, r8
    r11 = t45;

    // 0x141737a3f: sete r8b
    r8 = t46;

    // 0x141737a43: mov r11, r8
    r11 = v4251;

    // 0x141737a50: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x141737a54: mov r10, r14
    r10 = v4257;

    // 0x141737a57: xor r10, r9
    r10 = v4255;

    // 0x141737a5e: mov rcx, r10
    rcx = v4268;

    // 0x141737a65: mov r8, r10
    r8 = v4268;

    // 0x141737a7d: and r11d, ebx
    r11 = t47;

    // 0x141737a95: mov r9, r14
    r9 = v4257;

    // 0x141737a98: xor r9, rsi
    r9 = v4340;

    // 0x141737a9f: mov rcx, r9
    rcx = v4351;

    // 0x141737aa6: mov rdx, r9
    rdx = v4351;

    // 0x141737ac4: mov r9, r14
    r9 = v4257;

    // 0x141737ac7: xor r9, rsi
    r9 = v4398;

    // 0x141737ace: mov rcx, r9
    rcx = v4409;

    // 0x141737ad5: mov r10, r9
    r10 = v4409;

    // 0x141737b03: imul rdi, r11
    rdi = t48;

    // 0x141737b1f: sub r12, rdi
    r12 = t49;

    // 0x141737b36: mov r8, r14
    r8 = v4257;

    // 0x141737b39: xor r8, rsi
    r8 = v4532;

    // 0x141737b40: mov rcx, r8
    rcx = v4543;

    // 0x141737b47: mov r9, r8
    r9 = v4543;

    // 0x141737b70: mov r9, rsi
    r9 = v4614;

    // 0x141737b7d: mov r8, r14
    r8 = v4257;

    // 0x141737b80: xor r8, rsi
    r8 = v4618;

    // 0x141737b87: mov rcx, r8
    rcx = v4629;

    // 0x141737b8e: mov r10, r8
    r10 = v4629;

    // 0x141737b9e: mov r14, r9
    r14 = v4660;

    // 0x141737bb2: add r12, rdi
    r12 = v4474;

    // 0x141737bb5: mov rcx, r10
    rcx = v4680;

    // 0x141737bb8: sub rcx, r12
    rcx = t50;

    // 0x141737bc5: add rbx, rcx
    rbx = t51;

    // 0x141737bc8: mov r10, qword ptr [rbp - 0x10]
    r10 = v2868;

    // 0x141737be1: mov rdi, r13
    rdi = v3907;

    // 0x141737be4: xor rdi, rdx
    rdi = t52;

    // 0x141737be7: imul rdi, rdx
    rdi = t53;

    // 0x141737beb: mov rcx, rdi
    rcx = v4761;

    // 0x141737bee: shr rcx, 0x3c
    rcx = t54;

    // 0x141737bf2: mov rsi, rdi
    rsi = v4761;

    // 0x141737bf5: shr rsi, 0x20
    rsi = t55;

    // 0x141737bf9: shr rsi, cl
    rsi = t56;

    // 0x141737c06: sub rax, r12
    rax = t57;

    // 0x141737c09: sub rax, rbx
    rax = v4792;

    // 0x141737c0c: xor rsi, rdi
    rsi = t58;

    // 0x141737c0f: imul rsi, rdx
    rsi = t59;

    // 0x141737c1d: mov r8, r13
    r8 = v3907;

    // 0x141737c20: xor r8, rdi
    r8 = t60;

    // 0x141737c23: imul r8, rdi
    r8 = t61;

    // 0x141737c27: mov rcx, r8
    rcx = v4830;

    // 0x141737c2a: shr rcx, 0x3c
    rcx = t62;

    // 0x141737c2e: mov rdx, r8
    rdx = v4830;

    // 0x141737c31: shr rdx, 0x20
    rdx = t63;

    // 0x141737c35: shr rdx, cl
    rdx = t64;

    // 0x141737c38: xor rdx, r8
    rdx = t65;

    // 0x141737c3b: imul rdx, rdi
    rdx = t66;

    // 0x141737c3f: xor rsi, rdx
    rsi = t67;

    // 0x141737c4c: mov r8, r13
    r8 = v3907;

    // 0x141737c4f: xor r8, rdi
    r8 = t68;

    // 0x141737c52: imul r8, rdi
    r8 = t69;

    // 0x141737c56: mov rcx, r8
    rcx = v4888;

    // 0x141737c59: shr rcx, 0x3c
    rcx = t70;

    // 0x141737c5d: mov r9, r8
    r9 = v4888;

    // 0x141737c60: shr r9, 0x20
    r9 = t71;

    // 0x141737c64: shr r9, cl
    r9 = t72;

    // 0x141737c71: xor rcx, rsi
    rcx = t73;

    // 0x141737c74: xor r9, r8
    r9 = t74;

    // 0x141737c77: imul r9, rdi
    r9 = t75;

    // 0x141737c7b: xor r9, rdx
    r9 = t76;

    // 0x141737c88: xor rsi, r9
    rsi = t77;

    // 0x141737c8e: mov r8, qword ptr [rbp - 8]
    r8 = v2887;

    // 0x141737ca5: mov rdi, r10
    rdi = v4964;

    // 0x141737ca8: or rdi, r9
    rdi = v4977;

    // 0x141737cb3: or rsi, rcx
    rsi = t78;

    // 0x141737cb6: sete sil
    rsi = t79;

    // 0x141737cba: and sil, r8b
    rsi = t80;

    // 0x141737cc7: mov r8, r13
    r8 = v3907;

    // 0x141737cca: xor r8, rdi
    r8 = t81;

    // 0x141737ccd: imul r8, rdi
    r8 = t82;

    // 0x141737cd1: mov rcx, r8
    rcx = v5041;

    // 0x141737cd4: shr rcx, 0x3c
    rcx = t83;

    // 0x141737cd8: mov r9, r8
    r9 = v5041;

    // 0x141737cdb: shr r9, 0x20
    r9 = t84;

    // 0x141737cdf: shr r9, cl
    r9 = t85;

    // 0x141737ce2: xor r9, r8
    r9 = t86;

    // 0x141737ce5: imul r9, rdi
    r9 = t87;

    // 0x141737ce9: xor r9, rdx
    r9 = t88;

    // 0x141737cfb: sete dil
    rdi = t89;

    // 0x141737cff: mov r9, rdi
    r9 = v5105;

    // 0x141737d0c: mov r8, r13
    r8 = v3907;

    // 0x141737d0f: xor r8, rdi
    r8 = t90;

    // 0x141737d12: imul r8, rdi
    r8 = t91;

    // 0x141737d16: mov rcx, r8
    rcx = v5120;

    // 0x141737d19: shr rcx, 0x3c
    rcx = t92;

    // 0x141737d1d: mov r15, r8
    r15 = v5120;

    // 0x141737d20: shr r15, 0x20
    r15 = t93;

    // 0x141737d24: shr r15, cl
    r15 = t94;

    // 0x141737d32: xor r15, r8
    r15 = t95;

    // 0x141737d35: imul r15, rdi
    r15 = t96;

    // 0x141737d39: xor r15, rdx
    r15 = t97;

    // 0x141737d3c: mov rcx, r15
    rcx = v5180;

    // 0x141737d3f: sub rcx, r12
    rcx = t98;

    // 0x141737d42: sub rcx, rbx
    rcx = v5189;

    // 0x141737d45: sub rcx, rax
    rcx = v5197;

    // 0x141737d52: add rdx, rcx
    rdx = t99;

    // 0x141737d55: add r12, qword ptr [rbp - 0x60]
    r12 = t100;

    // 0x141737d59: add r12, rbx
    r12 = v5223;

    // 0x141737d5c: add r12, rax
    r12 = v5231;

    // 0x141737d63: add r12, rdx
    r12 = v5239;

    // 0x141737d70: mov r9, r13
    r9 = v3907;

    // 0x141737d73: and rax, r13
    rax = t101;

    // 0x141737d76: add rax, rax
    rax = t102;

    // 0x141737d83: add rcx, r13
    rcx = t103;

    // 0x141737d86: mov rdx, rcx
    rdx = v5280;

    // 0x141737d89: sub rcx, rax
    rcx = t104;

    // 0x141737d96: and rdx, rsi
    rdx = t105;

    // 0x141737d99: mov r10, r13
    r10 = v3907;

    // 0x141737d9c: shr r10, 0x28
    r10 = t106;

    // 0x141737da0: mov rdi, r13
    rdi = v3907;

    // 0x141737da3: shr rdi, 0x27
    rdi = t107;

    // 0x141737da7: and edi, 0xcd1d
    rdi = t108;

    // 0x141737dba: mov r8d, r10d
    r8 = t109;

    // 0x141737dbd: adc r8d, 0
    r8 = t110;

    // 0x141737dc1: and rcx, rsi
    rcx = t111;

    // 0x141737dc7: sbb r8d, edi
    r8 = t112;

    // 0x141737dca: add r8d, 0xff80668e
    r8 = t113;

    // 0x141737dd1: shl r8, 0x28
    r8 = t114;

    // 0x141737dd5: or r8, rcx
    r8 = t115;

    // 0x141737dd8: mov r11, qword ptr [rbp - 0x28]
    r11 = v3072;

    // 0x141737ddc: mov rdx, r11
    rdx = v5402;

    // 0x141737ddf: sub rdx, r8
    rdx = t116;

    // 0x141737de2: imul rdx, qword ptr [rbp - 0x50]
    rdx = t117;

    // 0x141737de7: add rdx, r8
    rdx = t118;

    // 0x141737df4: and rcx, r13
    rcx = t119;

    // 0x141737df7: add rcx, rcx
    rcx = t120;

    // 0x141737e04: add rsi, r13
    rsi = t121;

    // 0x141737e07: mov r8, rsi
    r8 = v5445;

    // 0x141737e0a: sub rsi, rcx
    rsi = t122;

    // 0x141737e0d: or r14, qword ptr [rbp - 0x18]
    r14 = v4491;

    // 0x141737e11: mov rbx, r14
    rbx = v5463;

    // 0x141737e14: mov r14, qword ptr [rbp - 0x40]
    r14 = v3855;

    // 0x141737e2b: mov rax, r9
    rax = v5261;

    // 0x141737e2e: and rax, r13
    rax = t123;

    // 0x141737e31: and r8, r13
    r8 = t124;

    // 0x141737e34: shr r9, 0x29
    r9 = t125;

    // 0x141737e38: and r10d, 0x7d7feb
    r10 = t126;

    // 0x141737e42: adc r9d, 0
    r9 = t127;

    // 0x141737e46: and rsi, r13
    rsi = t128;

    // 0x141737e4c: sbb r9d, r10d
    r9 = t129;

    // 0x141737e4f: add r9d, 0x7ebff5
    r9 = t130;

    // 0x141737e56: shl r9, 0x29
    r9 = t131;

    // 0x141737e5a: or r9, rsi
    r9 = t132;

    // 0x141737e67: imul r8, r11
    r8 = t133;

    // 0x141737e6b: shr r9, cl
    r9 = t134;

    // 0x141737e6e: sub r9, rdx
    r9 = t135;

    // 0x141737e71: mov rsi, rbx
    rsi = v5470;

    // 0x141737e7c: sub r8, rdx
    r8 = t136;

    // 0x141737e7f: add rdx, r9
    rdx = v5418;

    // 0x141737e82: sub r8, r9
    r8 = v5626;

    // 0x141737e85: mov rax, qword ptr [rbp - 8]
    rax = v5151;

    // 0x141737e89: or rax, qword ptr [rbp - 0x10]
    rax = v4992;

    // 0x141737e91: mov rcx, rax
    rcx = v5652;

    // 0x141737e94: add r8, rdx
    r8 = v5634;

    // 0x141737ea1: mov rax, qword ptr [rbp - 0x90]
    rax = v3085;

    // 0x141737ea8: imul rbx, rax
    rbx = t137;

    // 0x141737eb4: add rbx, rax
    rbx = v5675;

    // 0x141737ec1: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x141737ecd: add r11, rax
    r11 = v5706;

    // 0x141737eda: mov rax, qword ptr [rbp - 0x98]
    rax = v3111;

    // 0x141737ee1: imul r10, rax
    r10 = t138;

    // 0x141737ee9: add r10, rax
    r10 = v5726;

    // 0x141737eec: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x141737ef0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3680;

    // 0x141737ef4: sub rdx, rcx
    rdx = v5746;

    // 0x141737f08: add rdx, rcx
    rdx = v5744;

    // 0x141737f0f: sub rax, rdx
    rax = v5762;

    // 0x141737f31: mov rax, rdi
    rax = v5810;

    // 0x141737f34: xor rax, r13
    rax = v5812;

    // 0x141737f3b: mov rcx, rax
    rcx = v5823;

    // 0x141737f42: mov rdx, rax
    rdx = v5823;

    // 0x141737f59: mov rsi, rdi
    rsi = v5810;

    // 0x141737f5c: xor rsi, r14
    rsi = v5859;

    // 0x141737f63: mov rcx, rsi
    rcx = v5870;

    // 0x141737f6a: mov rax, rsi
    rax = v5870;

    // 0x141737f8c: mov r14, rdi
    r14 = v5810;

    // 0x141737f8f: xor r14, rsi
    r14 = v5921;

    // 0x141737f96: mov rcx, r14
    rcx = v5932;

    // 0x141737f9d: mov r13, r14
    r13 = v5932;

    // 0x141737fcb: or rax, rcx
    rax = v5963;

    // 0x141737fd8: xor rdi, rsi
    rdi = v6004;

    // 0x141737fdf: mov rcx, rdi
    rcx = v6013;

    // 0x141737fe6: mov r14, rdi
    r14 = v6013;

    // 0x141738007: mov r13, qword ptr [rbp - 8]
    r13 = v5151;

    // 0x14173800b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4977;

    // 0x14173800f: or rsi, r13
    rsi = v6069;

    // 0x141738014: or rcx, rax
    rcx = v5997;

    // 0x141738021: lea r14, [rcx + r12 + 0x37257]
    r14 = t139;

    // 0x141738029: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x141738051: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x14173805b: or rdx, rax
    rdx = v6159;

    // 0x14173806c: add r9, qword ptr [rbp - 0x38]
    r9 = v5769;

    // 0x141738070: sub rax, r9
    rax = v6175;

    // 0x141738077: add rax, r9
    rax = v6179;

    // 0x14173809d: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3124;

    // 0x1417380a4: lea rdx, [rsi + r11]
    rdx = t140;

    // 0x1417380a8: imul rdx, qword ptr [rbp - 0x50]
    rdx = t141;

    // 0x1417380ad: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3098;

    // 0x1417380b1: mov r8d, edi
    r8 = t142;

    // 0x1417380b4: and edi, 0xf1270d22
    rdi = t143;

    // 0x1417380ba: add rdi, rdi
    rdi = t144;

    // 0x1417380bd: sub r8, rdi
    r8 = t145;

    // 0x1417380c5: add rdi, r8
    rdi = t146;

    // 0x1417380d2: add r8, rdi
    r8 = t147;

    // 0x1417380d5: mov r9, r8
    r9 = v6286;

    // 0x1417380d8: or r8, 0x3ff
    r8 = t148;

    // 0x1417380df: mov r10, rdi
    r10 = v6276;

    // 0x1417380e2: sub rdi, r8
    rdi = t149;

    // 0x1417380ef: and r9, rbx
    r9 = t150;

    // 0x1417380f2: and r10, rbx
    r10 = t151;

    // 0x1417380fb: seta r8b
    r8 = t152;

    // 0x1417380ff: and rdi, rbx
    rdi = t153;

    // 0x141738105: sbb r8d, 0
    r8 = t154;

    // 0x141738109: shl r8, 0x29
    r8 = t155;

    // 0x14173810d: add rdi, rsi
    rdi = t156;

    // 0x141738110: sub rdi, rdx
    rdi = t157;

    // 0x141738113: add rdi, r8
    rdi = t158;

    // 0x141738125: imul r8, r11
    r8 = t159;

    // 0x141738129: add r8, rsi
    r8 = t160;

    // 0x14173812c: sub r8, rdx
    r8 = t161;

    // 0x14173812f: add rdx, rax
    rdx = t162;

    // 0x141738132: sub r8, rdi
    r8 = v6419;

    // 0x141738135: add rdx, rdi
    rdx = v6427;

    // 0x141738142: add rax, rdx
    rax = t163;

    // 0x141738145: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5663;

    // 0x14173814d: add rax, r8
    rax = v6453;

    // 0x141738162: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4680;

    // 0x141738171: sub r15, rsi
    r15 = t164;

    // 0x141738174: sub r15, rax
    r15 = v6502;

    // 0x141738181: add rdx, r15
    rdx = t165;

    // 0x14173818c: add rsi, rax
    rsi = v6532;

    // 0x14173819c: add rax, rdx
    rax = v6550;

    // 0x1417381b1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4491;

    // 0x1417381ce: add rcx, rdx
    rcx = v6094;

    // 0x1417381d6: sub rdx, rcx
    rdx = v6595;

    // 0x1417381d9: mov rsi, rdx
    rsi = v6611;

    // 0x1417381e6: add rdx, rsi
    rdx = v6621;

    // 0x1417381ed: add rax, qword ptr [rbp - 0x68]
    rax = v2944;

    // 0x1417381f1: add rax, rcx
    rax = v6635;

    // 0x1417381f4: add rax, rdx
    rax = v6643;

    // 0x141738204: add rcx, r14
    rcx = t166;

    // 0x14173820e: pop rbp
    rbp = v2057;

    // 0x14044ded4: mov rsp, r12
    rsp = v6098;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5665;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5696;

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
    r9 = v5736;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6199;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6467;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v6759;

    // 0x1401b0888: mov rdi, rcx
    rdi = v6703;

    // 0x1401b0895: mov rdx, rcx
    rdx = v6703;

    // 0x1401b0898: imul rdx, rax
    rdx = t167;

    // 0x1401b089c: mov rbx, rdx
    rbx = v6833;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t168;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v6833;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t169;

    // 0x1401b08aa: shr rbx, cl
    rbx = t170;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t171;

    // 0x1401b08b0: imul rbx, rax
    rbx = t172;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t173;

    // 0x1401b08c1: imul rax, rbx
    rax = t174;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t175;

    // 0x1401b08d2: xor rcx, rax
    rcx = t176;

    // 0x1401b08df: imul rax, rbx
    rax = t177;

    // 0x1401b08ed: xor r8, rax
    r8 = t178;

    // 0x1401b08fa: imul rax, rbx
    rax = t179;

    // 0x1401b0905: sub r9, rax
    r9 = t180;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t181;
    *(uint8_t*)0x7fff001fee4e = t182;
    *(uint8_t*)0x7fff001fee4d = t183;
    *(uint8_t*)0x7fff001fee4c = t184;
    *(uint8_t*)0x7fff001fee4b = t185;
    *(uint8_t*)0x7fff001fee4a = t186;
    *(uint8_t*)0x7fff001fee49 = t187;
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
    *(uint8_t*)0x7fff001fee77 = t188;
    *(uint8_t*)0x7fff001fee76 = t189;
    *(uint8_t*)0x7fff001fee75 = t190;
    *(uint8_t*)0x7fff001fee74 = t191;
    *(uint8_t*)0x7fff001fee73 = t192;
    *(uint8_t*)0x7fff001fee72 = t193;
    *(uint8_t*)0x7fff001fee71 = t194;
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
    *(uint8_t*)0x7fff001fee97 = t195;
    *(uint8_t*)0x7fff001fee96 = t196;
    *(uint8_t*)0x7fff001fee95 = t197;
    *(uint8_t*)0x7fff001fee94 = t198;
    *(uint8_t*)0x7fff001fee93 = t199;
    *(uint8_t*)0x7fff001fee92 = t200;
    *(uint8_t*)0x7fff001fee91 = t201;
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
    *(uint8_t*)0x7fff001feecf = t202;
    *(uint8_t*)0x7fff001feece = t203;
    *(uint8_t*)0x7fff001feecd = t204;
    *(uint8_t*)0x7fff001feecc = t205;
    *(uint8_t*)0x7fff001feecb = t206;
    *(uint8_t*)0x7fff001feeca = t207;
    *(uint8_t*)0x7fff001feec9 = t208;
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
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001fef2f = t216;
    *(uint8_t*)0x7fff001fef2e = t217;
    *(uint8_t*)0x7fff001fef2d = t218;
    *(uint8_t*)0x7fff001fef2c = t219;
    *(uint8_t*)0x7fff001fef2b = t220;
    *(uint8_t*)0x7fff001fef2a = t221;
    *(uint8_t*)0x7fff001fef29 = t222;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t223;
    *(uint8_t*)0x7fff001fef3e = t224;
    *(uint8_t*)0x7fff001fef3d = t225;
    *(uint8_t*)0x7fff001fef3c = t226;
    *(uint8_t*)0x7fff001fef3b = t227;
    *(uint8_t*)0x7fff001fef3a = t228;
    *(uint8_t*)0x7fff001fef39 = t229;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t230;
    *(uint8_t*)0x7fff001fef46 = t231;
    *(uint8_t*)0x7fff001fef45 = t232;
    *(uint8_t*)0x7fff001fef44 = t233;
    *(uint8_t*)0x7fff001fef43 = t234;
    *(uint8_t*)0x7fff001fef42 = t235;
    *(uint8_t*)0x7fff001fef41 = t236;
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
    *(uint8_t*)0x7fff001fef67 = t237;
    *(uint8_t*)0x7fff001fef66 = t238;
    *(uint8_t*)0x7fff001fef65 = t239;
    *(uint8_t*)0x7fff001fef64 = t240;
    *(uint8_t*)0x7fff001fef63 = t241;
    *(uint8_t*)0x7fff001fef62 = t242;
    *(uint8_t*)0x7fff001fef61 = t243;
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
    *(uint8_t*)0x7fff001fef97 = t244;
    *(uint8_t*)0x7fff001fef96 = t245;
    *(uint8_t*)0x7fff001fef95 = t246;
    *(uint8_t*)0x7fff001fef94 = t247;
    *(uint8_t*)0x7fff001fef93 = t248;
    *(uint8_t*)0x7fff001fef92 = t249;
    *(uint8_t*)0x7fff001fef91 = t250;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t251;
    *(uint8_t*)0x7fff001fef9e = t252;
    *(uint8_t*)0x7fff001fef9d = t253;
    *(uint8_t*)0x7fff001fef9c = t254;
    *(uint8_t*)0x7fff001fef9b = t255;
    *(uint8_t*)0x7fff001fef9a = t256;
    *(uint8_t*)0x7fff001fef99 = t257;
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
    *(uint8_t*)0x7fff001fefb7 = t258;
    *(uint8_t*)0x7fff001fefb6 = t259;
    *(uint8_t*)0x7fff001fefb5 = t260;
    *(uint8_t*)0x7fff001fefb4 = t261;
    *(uint8_t*)0x7fff001fefb3 = t262;
    *(uint8_t*)0x7fff001fefb2 = t263;
    *(uint8_t*)0x7fff001fefb1 = t264;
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

    // 0x140419bd4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140181d76: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140181d87: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14173759b: push rbp
    *(uint8_t*)0x7fff001fee37 = t237;
    *(uint8_t*)0x7fff001fee36 = t238;
    *(uint8_t*)0x7fff001fee35 = t239;
    *(uint8_t*)0x7fff001fee34 = t240;
    *(uint8_t*)0x7fff001fee33 = t241;
    *(uint8_t*)0x7fff001fee32 = t242;
    *(uint8_t*)0x7fff001fee31 = t243;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417375b6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1417375e4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x14173760c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7b26f4cce2bad4e0;

    // 0x141737615: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2887;

    // 0x141737625: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xc003c3f86ae44ba8;

    // 0x14173762b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2919;

    // 0x141737639: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xc003c3f86ae44ba7;

    // 0x141737657: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2944;

    // 0x141737668: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x14173768d: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x56;
    *(uint8_t*)0x7fff001fedd6 = 0xfb;
    *(uint8_t*)0x7fff001fedd5 = 0xe9;
    *(uint8_t*)0x7fff001fedd4 = 0xa5;
    *(uint8_t*)0x7fff001fedd3 = 0x6c;
    *(uint8_t*)0x7fff001fedd2 = 0xaa;
    *(uint8_t*)0x7fff001fedd1 = 0x1c;
    *(uint64_t*)0x7fff001fedd0 = v3059;

    // 0x141737696: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t265;
    *(uint8_t*)0x7fff001fee0e = t266;
    *(uint8_t*)0x7fff001fee0d = t267;
    *(uint8_t*)0x7fff001fee0c = t268;
    *(uint8_t*)0x7fff001fee0b = t269;
    *(uint8_t*)0x7fff001fee0a = t270;
    *(uint8_t*)0x7fff001fee09 = t271;
    *(uint64_t*)0x7fff001fee08 = v3072;

    // 0x14173769f: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t272;
    *(uint8_t*)0x7fff001feda6 = t273;
    *(uint8_t*)0x7fff001feda5 = t274;
    *(uint8_t*)0x7fff001feda4 = t275;
    *(uint8_t*)0x7fff001feda3 = t276;
    *(uint8_t*)0x7fff001feda2 = t277;
    *(uint8_t*)0x7fff001feda1 = t278;
    *(uint64_t*)0x7fff001feda0 = v3085;

    // 0x1417376ae: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t279;
    *(uint8_t*)0x7fff001fedee = t280;
    *(uint8_t*)0x7fff001feded = t281;
    *(uint8_t*)0x7fff001fedec = t282;
    *(uint8_t*)0x7fff001fedeb = t283;
    *(uint8_t*)0x7fff001fedea = t284;
    *(uint8_t*)0x7fff001fede9 = t285;
    *(uint64_t*)0x7fff001fede8 = v3098;

    // 0x1417376ba: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t286;
    *(uint8_t*)0x7fff001fed9e = t287;
    *(uint8_t*)0x7fff001fed9d = t288;
    *(uint8_t*)0x7fff001fed9c = t289;
    *(uint8_t*)0x7fff001fed9b = t290;
    *(uint8_t*)0x7fff001fed9a = t291;
    *(uint8_t*)0x7fff001fed99 = t292;
    *(uint64_t*)0x7fff001fed98 = v3111;

    // 0x1417376c9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t293;
    *(uint8_t*)0x7fff001fed8e = t294;
    *(uint8_t*)0x7fff001fed8d = t295;
    *(uint8_t*)0x7fff001fed8c = t296;
    *(uint8_t*)0x7fff001fed8b = t297;
    *(uint8_t*)0x7fff001fed8a = t298;
    *(uint8_t*)0x7fff001fed89 = t299;
    *(uint64_t*)0x7fff001fed88 = v3124;

    // 0x1417376f5: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x141737724: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x141737762: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173776a: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0x4e75;

    // 0x14173779a: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417377a8: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417377b9: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x6e2f;

    // 0x141737817: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x11fb;

    // 0x141737834: cmp di, r10w
    *(bytes<0>*)<sym> = 0xf9;

    // 0x14173784b: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3680;

    // 0x141737859: mov dword ptr [rdi + rsi], r11d
    *(uint8_t*)0x7fff001fed7b = 0x36;
    *(uint8_t*)0x7fff001fed7a = 0x3a;
    *(uint8_t*)0x7fff001fed79 = 0xaa;
    *(uint8_t*)0x7fff001fed78 = 0xf2;
    *(uint32_t*)0x7fff001fed78 = 0x363aaaf2;

    // 0x141737a3c: cmp r11, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x141737a79: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v3897;

    // 0x141737a7d: and r11d, ebx
    *(bytes<0>*)<sym> = t301;

    // 0x141737a80: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t302;
    *(uint8_t*)0x7fff001fede6 = t303;
    *(uint8_t*)0x7fff001fede5 = t304;
    *(uint8_t*)0x7fff001fede4 = t305;
    *(uint8_t*)0x7fff001fede3 = t306;
    *(uint8_t*)0x7fff001fede2 = t307;
    *(uint8_t*)0x7fff001fede1 = t308;
    *(uint64_t*)0x7fff001fede0 = v4311;

    // 0x141737b07: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x33;
    *(uint8_t*)0x7fff001fedf6 = 0x97;
    *(uint8_t*)0x7fff001fedf5 = 0xc9;
    *(uint8_t*)0x7fff001fedf4 = 0x96;
    *(uint8_t*)0x7fff001fedf3 = 0x3d;
    *(uint8_t*)0x7fff001fedf2 = 0x14;
    *(uint8_t*)0x7fff001fedf1 = 0x84;
    *(uint64_t*)0x7fff001fedf0 = v3855;

    // 0x141737b11: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4491;

    // 0x141737b69: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8a77dc2afb9eecfb;

    // 0x141737bab: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x9b;
    *(uint8_t*)0x7fff001fedae = 0xb1;
    *(uint8_t*)0x7fff001fedad = 0xa6;
    *(uint8_t*)0x7fff001fedac = 0x40;
    *(uint8_t*)0x7fff001fedab = 0x3d;
    *(uint8_t*)0x7fff001fedaa = 0x41;
    *(uint8_t*)0x7fff001feda9 = 0xe8;
    *(uint64_t*)0x7fff001feda8 = v4680;

    // 0x141737bd3: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4660;

    // 0x141737c99: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4964;

    // 0x141737ca1: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4977;

    // 0x141737cab: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4992;

    // 0x141737cf8: cmp r9, rcx
    *(bytes<0>*)<sym> = t309;

    // 0x141737d2e: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5151;

    // 0x141737da7: and edi, 0xcd1d
    *(bytes<0>*)<sym> = t310;

    // 0x141737db7: cmp rdx, r8
    *(bytes<0>*)<sym> = t311;

    // 0x141737dba: mov r8d, r10d
    *(bytes<0>*)<sym> = t312;

    // 0x141737dbd: adc r8d, 0
    *(bytes<0>*)<sym> = t313;

    // 0x141737dc4: cmp rdx, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x141737dc7: sbb r8d, edi
    *(bytes<0>*)<sym> = t315;

    // 0x141737dca: add r8d, 0xff80668e
    *(bytes<0>*)<sym> = t316;

    // 0x141737e38: and r10d, 0x7d7feb
    *(bytes<0>*)<sym> = t317;

    // 0x141737e3f: cmp r8, rax
    *(bytes<0>*)<sym> = t318;

    // 0x141737e42: adc r9d, 0
    *(bytes<0>*)<sym> = t319;

    // 0x141737e49: cmp r8, rsi
    *(bytes<0>*)<sym> = t320;

    // 0x141737e4c: sbb r9d, r10d
    *(bytes<0>*)<sym> = t321;

    // 0x141737e4f: add r9d, 0x7ebff5
    *(bytes<0>*)<sym> = t322;

    // 0x141737e74: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5470;

    // 0x141737eac: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5663;

    // 0x141737f0b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5769;

    // 0x141738030: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t323;
    *(uint8_t*)0x7fff001fee46 = t324;
    *(uint8_t*)0x7fff001fee45 = t325;
    *(uint8_t*)0x7fff001fee44 = t326;
    *(uint8_t*)0x7fff001fee43 = t327;
    *(uint8_t*)0x7fff001fee42 = t328;
    *(uint8_t*)0x7fff001fee41 = t329;
    *(uint64_t*)0x7fff001fee40 = v6096;

    // 0x141738034: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
    *(uint64_t*)0x7fff001fee48 = v5665;

    // 0x141738039: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
    *(uint64_t*)0x7fff001fee70 = v5696;

    // 0x14173803e: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5716;

    // 0x141738046: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t344;
    *(uint8_t*)0x7fff001fef2e = t345;
    *(uint8_t*)0x7fff001fef2d = t346;
    *(uint8_t*)0x7fff001fef2c = t347;
    *(uint8_t*)0x7fff001fef2b = t348;
    *(uint8_t*)0x7fff001fef2a = t349;
    *(uint8_t*)0x7fff001fef29 = t350;
    *(uint64_t*)0x7fff001fef28 = v5736;

    // 0x14173807a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6199;

    // 0x1417380b1: mov r8d, edi
    *(bytes<0>*)<sym> = t351;

    // 0x1417380b4: and edi, 0xf1270d22
    *(bytes<0>*)<sym> = t352;

    // 0x1417380f8: cmp r9, r10
    *(bytes<0>*)<sym> = t353;

    // 0x141738102: cmp r10, rdi
    *(bytes<0>*)<sym> = t354;

    // 0x141738105: sbb r8d, 0
    *(bytes<0>*)<sym> = t355;

    // 0x141738150: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
    *(uint64_t*)0x7fff001fefb0 = v6467;

    // 0x14173819f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0xe6;
    *(uint8_t*)0x7fff001fefdd = 0x83;
    *(uint8_t*)0x7fff001fefdc = 0xa2;
    *(uint8_t*)0x7fff001fefdb = 0xa5;
    *(uint8_t*)0x7fff001fefda = 0x11;
    *(uint8_t*)0x7fff001fefd9 = 0x67;
    *(uint64_t*)0x7fff001fefd8 = v6558;

    // 0x14044ded7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x14044dedc;

    // 0x14044dee4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x14044dee8;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t363;
    *(uint8_t*)0x7fff001feff6 = t364;
    *(uint8_t*)0x7fff001feff5 = t365;
    *(uint8_t*)0x7fff001feff4 = t366;
    *(uint8_t*)0x7fff001feff3 = t367;
    *(uint8_t*)0x7fff001feff2 = t368;
    *(uint8_t*)0x7fff001feff1 = t369;
    *(uint64_t*)0x7fff001feff0 = v6723;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t370;
    *(uint8_t*)0x7fff001fefee = t371;
    *(uint8_t*)0x7fff001fefed = t372;
    *(uint8_t*)0x7fff001fefec = t373;
    *(uint8_t*)0x7fff001fefeb = t374;
    *(uint8_t*)0x7fff001fefea = t375;
    *(uint8_t*)0x7fff001fefe9 = t376;
    *(uint64_t*)0x7fff001fefe8 = v6755;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t377;
    *(uint8_t*)0x7fff001fefe6 = t378;
    *(uint8_t*)0x7fff001fefe5 = t379;
    *(uint8_t*)0x7fff001fefe4 = t380;
    *(uint8_t*)0x7fff001fefe3 = t381;
    *(uint8_t*)0x7fff001fefe2 = t382;
    *(uint8_t*)0x7fff001fefe1 = t383;
    *(uint64_t*)0x7fff001fefe0 = v6753;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x997ba0c16493563a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t384;
    *(uint8_t*)0xf5f4a397417984f8 = t384;

    // 0x997ba0c16493563c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t385;
    *(uint8_t*)0xf5f4a397417984f8 = t385;

    // 0x997ba0c16493563e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t386;
    *(uint8_t*)0xf5f4a397417984f8 = t386;

    // 0x997ba0c164935640: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t387;
    *(uint8_t*)0xf5f4a397417984f8 = t387;

    // 0x997ba0c164935642: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t388;
    *(uint8_t*)0xf5f4a397417984f8 = t388;

    // 0x997ba0c164935644: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t389;
    *(uint8_t*)0xf5f4a397417984f8 = t389;

    // 0x997ba0c164935646: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t390;
    *(uint8_t*)0xf5f4a397417984f8 = t390;

    // 0x997ba0c164935648: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t391;
    *(uint8_t*)0xf5f4a397417984f8 = t391;

    // 0x997ba0c16493564a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t392;
    *(uint8_t*)0xf5f4a397417984f8 = t392;

    // 0x997ba0c16493564c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t393;
    *(uint8_t*)0xf5f4a397417984f8 = t393;

    // 0x997ba0c16493564e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t394;
    *(uint8_t*)0xf5f4a397417984f8 = t394;

    // 0x997ba0c164935650: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t395;
    *(uint8_t*)0xf5f4a397417984f8 = t395;

    // 0x997ba0c164935652: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t396;
    *(uint8_t*)0xf5f4a397417984f8 = t396;

    // 0x997ba0c164935654: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t397;
    *(uint8_t*)0xf5f4a397417984f8 = t397;

    // 0x997ba0c164935656: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t398;
    *(uint8_t*)0xf5f4a397417984f8 = t398;

    // 0x997ba0c164935658: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t399;
    *(uint8_t*)0xf5f4a397417984f8 = t399;

    // 0x997ba0c16493565a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t400;
    *(uint8_t*)0xf5f4a397417984f8 = t400;

    // 0x997ba0c16493565c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t401;
    *(uint8_t*)0xf5f4a397417984f8 = t401;

    // 0x997ba0c16493565e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t402;
    *(uint8_t*)0xf5f4a397417984f8 = t402;

    // 0x997ba0c164935660: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t403;
    *(uint8_t*)0xf5f4a397417984f8 = t403;

    // 0x997ba0c164935662: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t404;
    *(uint8_t*)0xf5f4a397417984f8 = t404;

    // 0x997ba0c164935664: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t405;
    *(uint8_t*)0xf5f4a397417984f8 = t405;

    // 0x997ba0c164935666: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t406;
    *(uint8_t*)0xf5f4a397417984f8 = t406;

    // 0x997ba0c164935668: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t407;
    *(uint8_t*)0xf5f4a397417984f8 = t407;

    // 0x997ba0c16493566a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t408;
    *(uint8_t*)0xf5f4a397417984f8 = t408;

    // 0x997ba0c16493566c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t409;
    *(uint8_t*)0xf5f4a397417984f8 = t409;

    // 0x997ba0c16493566e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t410;
    *(uint8_t*)0xf5f4a397417984f8 = t410;

    // 0x997ba0c164935670: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t411;
    *(uint8_t*)0xf5f4a397417984f8 = t411;

    // 0x997ba0c164935672: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t412;
    *(uint8_t*)0xf5f4a397417984f8 = t412;

    // 0x997ba0c164935674: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t413;
    *(uint8_t*)0xf5f4a397417984f8 = t413;

    // 0x997ba0c164935676: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t414;
    *(uint8_t*)0xf5f4a397417984f8 = t414;

    // 0x997ba0c164935678: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t415;
    *(uint8_t*)0xf5f4a397417984f8 = t415;

    // 0x997ba0c16493567a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t416;
    *(uint8_t*)0xf5f4a397417984f8 = t416;

    // 0x997ba0c16493567c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t417;
    *(uint8_t*)0xf5f4a397417984f8 = t417;

    // 0x997ba0c16493567e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t418;
    *(uint8_t*)0xf5f4a397417984f8 = t418;

    // 0x997ba0c164935680: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t419;
    *(uint8_t*)0xf5f4a397417984f8 = t419;

    // 0x997ba0c164935682: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t420;
    *(uint8_t*)0xf5f4a397417984f8 = t420;

    // 0x997ba0c164935684: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t421;
    *(uint8_t*)0xf5f4a397417984f8 = t421;

    // 0x997ba0c164935686: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t422;
    *(uint8_t*)0xf5f4a397417984f8 = t422;

    // 0x997ba0c164935688: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t423;
    *(uint8_t*)0xf5f4a397417984f8 = t423;

    // 0x997ba0c16493568a: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t424;
    *(uint8_t*)0xf5f4a397417984f8 = t424;

    // 0x997ba0c16493568c: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t425;
    *(uint8_t*)0xf5f4a397417984f8 = t425;

    // 0x997ba0c16493568e: add byte ptr [rax], al
    *(uint8_t*)0xf5f4a397417984f8 = t426;
    *(uint8_t*)0xf5f4a397417984f8 = t426;
```
