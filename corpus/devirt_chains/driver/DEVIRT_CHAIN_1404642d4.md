# Devirtualized pseudocode — chain driver_1404642d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404642d4` |
| seed | `0x536cfdd87200a39` |
| insns_emulated | `4000` |
| expected_insns | `1554` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfd39f622ce9f0351` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1677 |
| raw mem_writes | 6145 |
| stmts after lifting | 7822 |
| constant-only writes before fold | 6248 |
| constant-only writes after fold  | 6248 |
| byte-stores coalesced | 217 |
| stmts killed by DCE | 5561 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xfd39f622ce9ef2e5
   rcx = 0xa1493984e957dff9
   rdx = 0x99de55ee18a7f397
   r12 = 0x582d1bdce9a66900
   r13 = 0x57aed1ab8bcfa7c0
   rsp = 0x7fff001fed18
   rip = 0xfd39f622ce9f0353
```

## CSE common sub-expressions

```
    t1 = (v2913 - v2877)
    t2 = (v2925 - v2883)
    t3 = (v2935 + v2927)
    t4 = (v2883 + v2877)
    t5 = (v2973 + v2958)
    t6 = concat(extract<63:8>(v2981), 0x0)
    t7 = (v3156 - v3149)
    t8 = (v3166 + v3158)
    t9 = (v3149 + v2877)
   t10 = (v3180 + v3176)
   t11 = (v2917 - v3213)
   t12 = (v3228 + v3220)
   t13 = (v3270 - v3238)
   t14 = (v3286 + v3278)
   t15 = (v3213 + v2877)
   t16 = (v3296 + v3238)
   t17 = (v3304 + v3312)
   t18 = (v3328 - v2915)
   t19 = (v3351 + v3341)
   t20 = (v3419 + v3358)
   t21 = (v3689 + v3341)
   t22 = (v3704 + v3696)
   t23 = (v2877 - v3714)
   t24 = (v3726 + v3716)
   t25 = (v3783 + v3733)
   t26 = zext<?>(v4016)
   t27 = concat(extract<63:8>(v4017), extract<7:0>(v4019))
   t28 = zext<?>(v4028)
   t29 = concat(extract<63:8>(v4029), (extract<7:0>((v4014 + v4019)) - extract<7:0>(v4019)))
   t30 = zext<?>(v4045)
   t31 = concat(extract<63:8>(v4046), (extract<7:0>(v4019) & 0x1f))
   t32 = concat(extract<63:8>(v4031), (extract<7:0>((v4014 + v4019)) & 0x1f))
   t33 = zext<?>(v4079)
   t34 = concat(0x0, (extract<7:0>((v4014 + v4019)) - extract<7:0>(v4019)))
   t35 = concat(extract<63:8>(v4080), 0x0)
   t36 = concat(extract<63:8>(v4089), ((extract<7:0>((v4014 + v4019)) - extract<7:0>(v4019)) & 0x1f))
   t37 = concat(extract<63:8>(v4029), ((extract<7:0>((v4014 + v4019)) - extract<7:0>(v4019)) & 0x1f))
   t38 = concat(0x0, -(zext<?>(v4143)))
   t39 = concat(0x0, (-(zext<?>(v4143)) << 0x5))
   t40 = zext<?>(v4172)
   t41 = (v4177 ^ v4175)
   t42 = (v4181 * v4175)
   t43 = (v4192 >> 0x3c)
   t44 = (v4201 >> 0x20)
   t45 = (v4203 >> (zext<64>(extract<7:0>(v4194)) & 0x3f))
   t46 = (v4210 ^ v4188)
   t47 = (v4226 ^ v4224)
   t48 = (v4228 * v4224)
   t49 = (v4239 >> 0x3c)
   t50 = (v4248 >> 0x20)
   t51 = (v4250 >> (zext<64>(extract<7:0>(v4241)) & 0x3f))
   t52 = (v4217 * v4175)
   t53 = (v4257 ^ v4235)
   t54 = (v4268 * v4224)
   t55 = (v4264 ^ v4275)
   t56 = (v4286 ^ v4279)
   t57 = concat(0x0, ((v4300 == 0) ? 0x1 : 0x0))
   t58 = (v4328 ^ v4315)
   t59 = (v4330 * v4315)
   t60 = (v4341 >> 0x3c)
   t61 = (v4350 >> 0x20)
   t62 = (v4352 >> (zext<64>(extract<7:0>(v4343)) & 0x3f))
   t63 = (v4359 ^ v4337)
   t64 = (v4366 * v4315)
   t65 = (v4373 ^ v4275)
   t66 = (v4395 ^ v4377)
   t67 = concat(0x0, ((v4409 == 0) ? 0x1 : 0x0))
   t68 = (v4404 | v4295)
   t69 = concat(0x0, ((v4436 == 1) ? 0x1 : 0x0))
   t70 = (v4442 ^ v4440)
   t71 = (v4444 * v4440)
   t72 = (v4455 >> 0x3c)
   t73 = (v4464 >> 0x20)
   t74 = (v4466 >> (zext<64>(extract<7:0>(v4457)) & 0x3f))
   t75 = (v4473 ^ v4451)
   t76 = (v4480 * v4440)
   t77 = (v4487 ^ v4275)
   t78 = concat(0x0, ((v4513 == 0) ? 0x1 : 0x0))
   t79 = concat(0x0, ((v4513 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4532)
   t81 = (v3785 * v4533)
   t82 = (v4571 - v4540)
   t83 = (v4596 + v3716)
   t84 = (v4603 - v4540)
   t85 = (v4540 + v4561)
   t86 = (v4619 + v4623)
   t87 = (v4611 - v4623)
   t88 = (v4643 + v4635)
   t89 = (v4689 + v3341)
   t90 = (v4704 + v4696)
   t91 = (v4716 + v3716)
   t92 = (v4731 + v4723)
   t93 = (v4743 + v3716)
   t94 = (v4733 * v4544)
   t95 = (v4762 - v4758)
   t96 = (v4750 - v4758)
   t97 = (v4758 + v4561)
   t98 = (v4780 + v4782)
   t99 = (v4772 - v4782)
  t100 = (v4813 + v4794)
  t101 = (v4860 + v2877)
  t102 = (v4862 + v4872)
  t103 = concat(extract<63:8>(v5154), 0x0)
  t104 = (v5837 * v5862)
  t105 = (v5868 + v5864)
  t106 = (v5878 - v5864)
  t107 = (v5854 - v5864)
  t108 = (v5870 + v5898)
  t109 = (v5888 - v5898)
  t110 = (v5929 + v5921)
  t111 = (v6005 ^ v6003)
  t112 = (v6007 * v6003)
  t113 = (v6018 >> 0x3c)
  t114 = (v6027 >> 0x20)
  t115 = (v6029 >> (zext<64>(extract<7:0>(v6020)) & 0x3f))
  t116 = (v6036 ^ v6014)
  t117 = (v6062 * v6003)
  t118 = (v6069 ^ v4275)
  t119 = (v6084 ^ v6080)
  t120 = (v6086 * v6080)
  t121 = (v6097 >> 0x3c)
  t122 = (v6106 >> 0x20)
  t123 = (v6108 >> (zext<64>(extract<7:0>(v6099)) & 0x3f))
  t124 = (v6122 + v6073)
  t125 = (v6115 ^ v6093)
  t126 = (v6132 * v6080)
  t127 = (v6143 ^ v6145)
  t128 = (v6147 * v6145)
  t129 = (v6158 >> 0x3c)
  t130 = (v6167 >> 0x20)
  t131 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
  t132 = (v6176 ^ v6154)
  t133 = (v6183 * v6145)
  t134 = (v6139 ^ v6190)
  t135 = (v6201 ^ v6203)
  t136 = (v6205 * v6203)
  t137 = (v6216 >> 0x3c)
  t138 = (v6225 >> 0x20)
  t139 = (v6227 >> (zext<64>(extract<7:0>(v6218)) & 0x3f))
  t140 = (v6241 ^ v6194)
  t141 = (v6234 ^ v6212)
  t142 = (v6250 * v6203)
  t143 = (v6257 ^ v6190)
  t144 = (v6268 ^ v6261)
  t145 = (v6124 * v5862)
  t146 = (v6270 | v6243)
  t147 = concat(0x0, ((v6308 == 1) ? 0x1 : 0x0))
  t148 = (v6312 ^ v6314)
  t149 = (v6316 * v6314)
  t150 = (v6327 >> 0x3c)
  t151 = (v6336 >> 0x20)
  t152 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
  t153 = (v6345 ^ v6323)
  t154 = (v6352 * v6314)
  t155 = (v6359 ^ v6190)
  t156 = concat(0x0, ((v6378 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6384)
  t158 = (v6405 ^ v6407)
  t159 = (v6409 * v6407)
  t160 = (v6420 >> 0x3c)
  t161 = (v6429 >> 0x20)
  t162 = (v6431 >> (zext<64>(extract<7:0>(v6422)) & 0x3f))
  t163 = (v6438 ^ v6416)
  t164 = (v6445 * v6407)
  t165 = (v6452 ^ v6190)
  t166 = (v6474 - v6292)
  t167 = (v6484 + v6476)
  t168 = (v6486 * v6392)
  t169 = (v6494 + v6292)
  t170 = (v6713 - v6498)
  t171 = (v6915 - v6498)
  t172 = (v6917 - v6723)
  t173 = (v6933 ^ v6935)
  t174 = (v6937 * v6935)
  t175 = (v6948 >> 0x3c)
  t176 = (v6957 >> 0x20)
  t177 = (v6959 >> (zext<64>(extract<7:0>(v6950)) & 0x3f))
  t178 = (v6973 + v6925)
  t179 = (v6966 ^ v6944)
  t180 = (v6983 * v6935)
  t181 = (v6994 ^ v6996)
  t182 = (v6998 * v6996)
  t183 = (v7009 >> 0x3c)
  t184 = (v7018 >> 0x20)
  t185 = (v7020 >> (zext<64>(extract<7:0>(v7011)) & 0x3f))
  t186 = (v7027 ^ v7005)
  t187 = (v7034 * v6996)
  t188 = (v6990 ^ v7041)
  t189 = (v7052 ^ v7045)
  t190 = (v7061 ^ v7063)
  t191 = (v7065 * v7063)
  t192 = (v7076 >> 0x3c)
  t193 = (v7085 >> 0x20)
  t194 = (v7087 >> (zext<64>(extract<7:0>(v7078)) & 0x3f))
  t195 = (v7094 ^ v7072)
  t196 = (v7101 * v7063)
  t197 = (v7108 ^ v7041)
  t198 = (v7119 ^ v7121)
  t199 = (v7123 * v7121)
  t200 = (v7134 >> 0x3c)
  t201 = (v7143 >> 0x20)
  t202 = (v7145 >> (zext<64>(extract<7:0>(v7136)) & 0x3f))
  t203 = (v7159 ^ v7112)
  t204 = (v7161 | v7054)
  t205 = (v7152 ^ v7130)
  t206 = (v7175 * v7121)
  t207 = (v7182 ^ v7041)
  t208 = (v7193 ^ v7186)
  t209 = (v7195 | v7168)
  t210 = concat(0x0, ((v7211 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7217)
  t212 = (v7238 ^ v7240)
  t213 = (v7242 * v7240)
  t214 = (v7253 >> 0x3c)
  t215 = (v7262 >> 0x20)
  t216 = (v7264 >> (zext<64>(extract<7:0>(v7255)) & 0x3f))
  t217 = (v7271 ^ v7249)
  t218 = (v7278 * v7240)
  t219 = (v7285 ^ v7041)
  t220 = (v7307 - v6498)
  t221 = (v7309 - v6723)
  t222 = (v7333 + v7325)
  t223 = (v7335 * v7225)
  t224 = (v7347 + v6498)
  t225 = (v7360 + v7343)
  t226 = (v7376 - v7368)
  t227 = (v7386 ^ v7388)
  t228 = (v7390 * v7388)
  t229 = (v7401 >> 0x3c)
  t230 = (v7410 >> 0x20)
  t231 = (v7412 >> (zext<64>(extract<7:0>(v7403)) & 0x3f))
  t232 = (v7419 ^ v7397)
  t233 = (v7433 ^ v7435)
  t234 = (v7437 * v7435)
  t235 = (v7448 >> 0x3c)
  t236 = (v7457 >> 0x20)
  t237 = (v7459 >> (zext<64>(extract<7:0>(v7450)) & 0x3f))
  t238 = (v7426 * v7388)
  t239 = (v7466 ^ v7444)
  t240 = (v7477 * v7435)
  t241 = (v7484 ^ v7473)
  t242 = (v7495 ^ v7497)
  t243 = (v7499 * v7497)
  t244 = (v7510 >> 0x3c)
  t245 = (v7519 >> 0x20)
  t246 = (v7521 >> (zext<64>(extract<7:0>(v7512)) & 0x3f))
  t247 = (v7535 ^ v7488)
  t248 = (v7528 ^ v7506)
  t249 = (v7544 * v7497)
  t250 = (v7551 ^ v7473)
  t251 = (v7562 ^ v7555)
  t252 = (v7564 | v7537)
  t253 = (v7578 ^ v7580)
  t254 = (v7582 * v7580)
  t255 = (v7593 >> 0x3c)
  t256 = (v7602 >> 0x20)
  t257 = (v7604 >> (zext<64>(extract<7:0>(v7595)) & 0x3f))
  t258 = (v7611 ^ v7589)
  t259 = (v7618 * v7580)
  t260 = (v7625 ^ v7473)
  t261 = (v7636 ^ v7629)
  t262 = (v7638 | v7571)
  t263 = concat(0x0, ((v7683 == 1) ? 0x1 : 0x0))
  t264 = (v7689 ^ v7691)
  t265 = (v7693 * v7691)
  t266 = (v7704 >> 0x3c)
  t267 = (v7713 >> 0x20)
  t268 = (v7715 >> (zext<64>(extract<7:0>(v7706)) & 0x3f))
  t269 = zext<?>(v7746)
  t270 = (v7722 ^ v7700)
  t271 = (v7754 * v7691)
  t272 = (v7761 ^ v7473)
  t273 = (v7765 - v6498)
  t274 = (v7772 - v6723)
  t275 = (v7788 - v7343)
  t276 = (v7796 - v7667)
  t277 = (v7812 + v7804)
  t278 = (v6498 + v2825)
  t279 = (v7822 + v7347)
  t280 = (v7830 + v7343)
  t281 = (v7838 + v7667)
  t282 = (v7854 + v7846)
  t283 = (v7814 * v7747)
  t284 = (v7856 + v7864)
  t285 = (v8201 - v8187)
  t286 = (v8183 - v8223)
  t287 = zext<?>(v8241)
  t288 = (v8252 - v8187)
  t289 = (v8233 * v8276)
  t290 = (v8225 + v8278)
  t291 = (v8268 - v8278)
  t292 = (v7868 | v7654)
  t293 = (v8290 * v8298)
  t294 = (v8305 + v8282)
  t295 = (v8328 | v4411)
  t296 = (v8337 | v8149)
  t297 = (v8330 | v8339)
  t298 = (v8376 * v8368)
  t299 = (v8384 - v8382)
  t300 = (v8368 - v8378)
  t301 = (v8400 - v8396)
  t302 = (v8386 - v8396)
  t303 = -(v8382)
  t304 = (v8438 - v8396)
  t305 = (v8454 + v8378)
  t306 = (v8428 * v8276)
  t307 = (v8446 - v8470)
  t308 = (v8490 + v8470)
  t309 = (v8482 * v8298)
  t310 = (v8498 + v8506)
  t311 = -(v8887)
  t312 = (v8889 * v8298)
  t313 = (v8897 + v8887)
  t314 = -(v8946)
  t315 = (v8948 * v8298)
  t316 = (v8956 + v8946)
  t317 = (v9036 | v9038)
  t318 = (v9040 | v8960)
  t319 = (v9087 * v8960)
  t320 = zext<?>(v9129)
  t321 = zext<?>(v9132)
  t322 = zext<?>(v9140)
  t323 = concat(extract<63:8>(v9141), extract<7:0>(v9132))
  t324 = concat(extract<63:8>(v8960), (extract<7:0>((v4014 + v4019)) & 0x1f))
  t325 = concat(extract<63:8>(v2981), (extract<7:0>(v9132) + zext<?>(v9154)))
  t326 = concat(extract<63:8>(v2981), ((extract<7:0>(v9132) + zext<?>(v9154)) - (extract<7:0>(v9132) + zext<?>(v9172))))
  t327 = concat(extract<63:8>(v2981), (((extract<7:0>(v9132) + zext<?>(v9154)) - (extract<7:0>(v9132) + zext<?>(v9172))) << 0x5))
  t328 = concat(extract<63:8>(v2981), ((((extract<7:0>(v9132) + zext<?>(v9154)) - (extract<7:0>(v9132) + zext<?>(v9172))) << 0x5) | ((extract<7:0>((v4014 + v4019)) - extract<7:0>(v4019)) & 0x1f)))
  t329 = (v9202 & 0xffffffffffffff00)
  t330 = zext<?>(v9212)
  t331 = (v9213 | v9204)
  t332 = (v9224 * v9215)
  t333 = (v9230 * v9215)
  t334 = (v9215 * v9236)
  t335 = (v9242 * v9232)
  t336 = (v9232 * v9222)
  t337 = (v9248 + v9238)
  t338 = (v9262 | v9022)
  t339 = (v9264 | v9038)
  t340 = (v9127 + v9252)
  t341 = (v9289 * v9282)
  t342 = (v9324 + v9252)
  t343 = (v9244 + v9226)
  t344 = (v9332 - v9297)
  t345 = (v9340 + v9297)
  t346 = (v9348 * v8298)
  t347 = (v9356 + v9364)
  t348 = (v9399 * v9391)
  t349 = -(v9416)
  t350 = (v9391 - v9401)
  t351 = (v9447 - v9443)
  t352 = (v9441 - v9443)
  t353 = (v9494 * v9278)
  t354 = concat(extract<63:8>(v9926), 0x0)
  t355 = concat(extract<63:8>(v9941), 0x1)
  t356 = concat(extract<63:8>(v9941), 0x0)
  t357 = (v10022 + v9443)
  t358 = (v10024 + v10032)
  t359 = -(v10034)
  t360 = (v10052 * v8298)
  t361 = (v10064 + v9401)
  t362 = (v10080 + v10032)
  t363 = (v10088 + v10060)
  t364 = (v10119 + v6456)
  t365 = (v10127 * v10156)
  t366 = (v10162 - v10158)
  t367 = (v10148 + v10164)
  t368 = (v10158 + v10184)
  t369 = (v10172 - v10184)
  t370 = (v10204 - v10188)
  t371 = (v10236 + v10228)
  t372 = (v10220 * v10246)
  t373 = (v10238 + v10248)
  t374 = (v10300 * v10302)
  t375 = (v10308 + v10304)
  t376 = (v10310 * v10156)
  t377 = (v10304 - v10318)
  t378 = (v10336 + v10344)
  t379 = (v10427 + v10282)
  t380 = (v10429 - v10332)
  t381 = (v10473 + v10471)
  t382 = (v10475 * v10246)
  t383 = (v10493 + v10501)
  t384 = (v10553 * v10302)
  t385 = (v10336 - v10348)
  t386 = (v10567 + v10559)
  t387 = (v10344 + v10581)
  t388 = (v10589 * v10246)
  t389 = (v10581 - v10597)
  t390 = (v10609 + v10601)
  t391 = (v10601 - v10619)
  t392 = (v10631 + v10623)
  t393 = (v10633 * v7747)
  t394 = (v10555 + v10282)
  t395 = (v10645 + v10318)
  t396 = (v10653 + v10348)
  t397 = (v10669 + v10597)
  t398 = (v10677 + v10619)
  t399 = (v10685 + v10641)
  t400 = (v10701 + v10693)
  t401 = (v10703 + v7881)
  t402 = (v10929 << 0xe)
  t403 = extract<63:56>(v2048)
  t404 = extract<55:48>(v2048)
  t405 = extract<47:40>(v2048)
  t406 = extract<39:32>(v2048)
  t407 = extract<31:24>(v2048)
  t408 = extract<23:16>(v2048)
  t409 = extract<15:8>(v2048)
  t410 = extract<63:56>(v2050)
  t411 = extract<55:48>(v2050)
  t412 = extract<47:40>(v2050)
  t413 = extract<39:32>(v2050)
  t414 = extract<31:24>(v2050)
  t415 = extract<23:16>(v2050)
  t416 = extract<15:8>(v2050)
  t417 = extract<63:56>(v2054)
  t418 = extract<55:48>(v2054)
  t419 = extract<47:40>(v2054)
  t420 = extract<39:32>(v2054)
  t421 = extract<31:24>(v2054)
  t422 = extract<23:16>(v2054)
  t423 = extract<15:8>(v2054)
  t424 = extract<63:56>(v2058)
  t425 = extract<55:48>(v2058)
  t426 = extract<47:40>(v2058)
  t427 = extract<39:32>(v2058)
  t428 = extract<31:24>(v2058)
  t429 = extract<23:16>(v2058)
  t430 = extract<15:8>(v2058)
  t431 = extract<63:56>(v2056)
  t432 = extract<55:48>(v2056)
  t433 = extract<47:40>(v2056)
  t434 = extract<39:32>(v2056)
  t435 = extract<31:24>(v2056)
  t436 = extract<23:16>(v2056)
  t437 = extract<15:8>(v2056)
  t438 = extract<63:56>(v2051)
  t439 = extract<55:48>(v2051)
  t440 = extract<47:40>(v2051)
  t441 = extract<39:32>(v2051)
  t442 = extract<31:24>(v2051)
  t443 = extract<23:16>(v2051)
  t444 = extract<15:8>(v2051)
  t445 = extract<63:56>(v2053)
  t446 = extract<55:48>(v2053)
  t447 = extract<47:40>(v2053)
  t448 = extract<39:32>(v2053)
  t449 = extract<31:24>(v2053)
  t450 = extract<23:16>(v2053)
  t451 = extract<15:8>(v2053)
  t452 = extract<63:56>(v2055)
  t453 = extract<55:48>(v2055)
  t454 = extract<47:40>(v2055)
  t455 = extract<39:32>(v2055)
  t456 = extract<31:24>(v2055)
  t457 = extract<23:16>(v2055)
  t458 = extract<15:8>(v2055)
  t459 = extract<63:56>(v2057)
  t460 = extract<55:48>(v2057)
  t461 = extract<47:40>(v2057)
  t462 = extract<39:32>(v2057)
  t463 = extract<31:24>(v2057)
  t464 = extract<23:16>(v2057)
  t465 = extract<15:8>(v2057)
  t466 = extract<63:56>(v2403)
  t467 = extract<55:48>(v2403)
  t468 = extract<47:40>(v2403)
  t469 = extract<39:32>(v2403)
  t470 = extract<31:24>(v2403)
  t471 = extract<23:16>(v2403)
  t472 = extract<15:8>(v2403)
  t473 = extract<63:56>(v2059)
  t474 = extract<55:48>(v2059)
  t475 = extract<47:40>(v2059)
  t476 = extract<39:32>(v2059)
  t477 = extract<31:24>(v2059)
  t478 = extract<23:16>(v2059)
  t479 = extract<15:8>(v2059)
  t480 = extract<63:56>(v2049)
  t481 = extract<55:48>(v2049)
  t482 = extract<47:40>(v2049)
  t483 = extract<39:32>(v2049)
  t484 = extract<31:24>(v2049)
  t485 = extract<23:16>(v2049)
  t486 = extract<15:8>(v2049)
  t487 = extract<63:56>(v2838)
  t488 = extract<55:48>(v2838)
  t489 = extract<47:40>(v2838)
  t490 = extract<39:32>(v2838)
  t491 = extract<31:24>(v2838)
  t492 = extract<23:16>(v2838)
  t493 = extract<15:8>(v2838)
  t494 = extract<63:56>(v2851)
  t495 = extract<55:48>(v2851)
  t496 = extract<47:40>(v2851)
  t497 = extract<39:32>(v2851)
  t498 = extract<31:24>(v2851)
  t499 = extract<23:16>(v2851)
  t500 = extract<15:8>(v2851)
  t501 = extract<63:56>(v2864)
  t502 = extract<55:48>(v2864)
  t503 = extract<47:40>(v2864)
  t504 = extract<39:32>(v2864)
  t505 = extract<31:24>(v2864)
  t506 = extract<23:16>(v2864)
  t507 = extract<15:8>(v2864)
  t508 = extract<63:56>(v2945)
  t509 = extract<55:48>(v2945)
  t510 = extract<47:40>(v2945)
  t511 = extract<39:32>(v2945)
  t512 = extract<31:24>(v2945)
  t513 = extract<23:16>(v2945)
  t514 = extract<15:8>(v2945)
  t515 = extract<63:56>(v3015)
  t516 = extract<55:48>(v3015)
  t517 = extract<47:40>(v3015)
  t518 = extract<39:32>(v3015)
  t519 = extract<31:24>(v3015)
  t520 = extract<23:16>(v3015)
  t521 = extract<15:8>(v3015)
  t522 = extract<63:56>(v3041)
  t523 = extract<55:48>(v3041)
  t524 = extract<47:40>(v3041)
  t525 = extract<39:32>(v3041)
  t526 = extract<31:24>(v3041)
  t527 = extract<23:16>(v3041)
  t528 = extract<15:8>(v3041)
  t529 = extract<63:56>(v3067)
  t530 = extract<55:48>(v3067)
  t531 = extract<47:40>(v3067)
  t532 = extract<39:32>(v3067)
  t533 = extract<31:24>(v3067)
  t534 = extract<23:16>(v3067)
  t535 = extract<15:8>(v3067)
  t536 = extract<63:56>(v3080)
  t537 = extract<55:48>(v3080)
  t538 = extract<47:40>(v3080)
  t539 = extract<39:32>(v3080)
  t540 = extract<31:24>(v3080)
  t541 = extract<23:16>(v3080)
  t542 = extract<15:8>(v3080)
  t543 = extract<63:56>(v3093)
  t544 = extract<55:48>(v3093)
  t545 = extract<47:40>(v3093)
  t546 = extract<39:32>(v3093)
  t547 = extract<31:24>(v3093)
  t548 = extract<23:16>(v3093)
  t549 = extract<15:8>(v3093)
  t550 = extract<63:56>(v2981)
  t551 = extract<55:48>(v2981)
  t552 = extract<47:40>(v2981)
  t553 = extract<39:32>(v2981)
  t554 = extract<31:24>(v2981)
  t555 = extract<23:16>(v2981)
  t556 = extract<15:8>(v2981)
  t557 = extract<63:56>(v2877)
  t558 = extract<55:48>(v2877)
  t559 = extract<47:40>(v2877)
  t560 = extract<39:32>(v2877)
  t561 = extract<31:24>(v2877)
  t562 = extract<23:16>(v2877)
  t563 = extract<15:8>(v2877)
  t564 = extract<63:56>(v3341)
  t565 = extract<55:48>(v3341)
  t566 = extract<47:40>(v3341)
  t567 = extract<39:32>(v3341)
  t568 = extract<31:24>(v3341)
  t569 = extract<23:16>(v3341)
  t570 = extract<15:8>(v3341)
  t571 = extract<31:0>(v4014)
  t572 = extract<31:0>((v4014 + v4019))
  t573 = extract<31:0>(v4019)
  t574 = (extract<7:0>(v4019) & 0x1f)
  t575 = (extract<7:0>((v4014 + v4019)) & 0x1f)
  t576 = extract<31:0>(v4033)
  t577 = extract<63:56>(v4029)
  t578 = extract<55:48>(v4029)
  t579 = extract<47:40>(v4029)
  t580 = extract<39:32>(v4029)
  t581 = extract<31:24>((v4014 + v4019))
  t582 = extract<23:16>((v4014 + v4019))
  t583 = extract<15:8>((v4014 + v4019))
  t584 = ((extract<7:0>((v4014 + v4019)) - extract<7:0>(v4019)) & 0x1f)
  t585 = (-(zext<?>(v4143)) << 0x5)
  t586 = zext<?>(v4171)
  t587 = extract<63:56>(v4179)
  t588 = extract<55:48>(v4179)
  t589 = extract<47:40>(v4179)
  t590 = extract<39:32>(v4179)
  t591 = extract<31:24>(v4172)
  t592 = extract<23:16>(v4172)
  t593 = extract<15:8>(v4172)
  t594 = extract<63:56>(v4275)
  t595 = extract<55:48>(v4275)
  t596 = extract<47:40>(v4275)
  t597 = extract<39:32>(v4275)
  t598 = extract<31:24>(v4275)
  t599 = extract<23:16>(v4275)
  t600 = extract<15:8>(v4275)
  t601 = (v4491 - v4498)
  t602 = (extract<31:0>(v4530) & extract<31:0>(v4438))
  t603 = extract<63:56>(v4533)
  t604 = extract<55:48>(v4533)
  t605 = extract<47:40>(v4533)
  t606 = extract<39:32>(v4533)
  t607 = extract<31:24>(v4532)
  t608 = extract<23:16>(v4532)
  t609 = extract<15:8>(v4532)
  t610 = extract<63:56>(v4879)
  t611 = extract<55:48>(v4879)
  t612 = extract<47:40>(v4879)
  t613 = extract<39:32>(v4879)
  t614 = extract<31:24>(v4879)
  t615 = extract<23:16>(v4879)
  t616 = extract<15:8>(v4879)
  t617 = extract<63:56>(v5154)
  t618 = extract<55:48>(v5154)
  t619 = extract<47:40>(v5154)
  t620 = extract<39:32>(v5154)
  t621 = extract<31:24>(v5154)
  t622 = extract<23:16>(v5154)
  t623 = extract<15:8>(v5154)
  t624 = extract<63:56>(v5375)
  t625 = extract<55:48>(v5375)
  t626 = extract<47:40>(v5375)
  t627 = extract<39:32>(v5375)
  t628 = extract<31:24>(v5375)
  t629 = extract<23:16>(v5375)
  t630 = extract<15:8>(v5375)
  t631 = extract<63:56>(v5902)
  t632 = extract<55:48>(v5902)
  t633 = extract<47:40>(v5902)
  t634 = extract<39:32>(v5902)
  t635 = extract<31:24>(v5902)
  t636 = extract<23:16>(v5902)
  t637 = extract<15:8>(v5902)
  t638 = extract<63:56>(v6277)
  t639 = extract<55:48>(v6277)
  t640 = extract<47:40>(v6277)
  t641 = extract<39:32>(v6277)
  t642 = extract<31:24>(v6277)
  t643 = extract<23:16>(v6277)
  t644 = extract<15:8>(v6277)
  t645 = (v6363 - v6370)
  t646 = (extract<31:0>(v6382) & extract<31:0>(v6310))
  t647 = extract<63:56>(v6385)
  t648 = extract<55:48>(v6385)
  t649 = extract<47:40>(v6385)
  t650 = extract<39:32>(v6385)
  t651 = extract<31:24>(v6384)
  t652 = extract<23:16>(v6384)
  t653 = extract<15:8>(v6384)
  t654 = extract<63:56>(v6456)
  t655 = extract<55:48>(v6456)
  t656 = extract<47:40>(v6456)
  t657 = extract<39:32>(v6456)
  t658 = extract<31:24>(v6456)
  t659 = extract<23:16>(v6456)
  t660 = extract<15:8>(v6456)
  t661 = (extract<31:0>(v7215) & 0x1)
  t662 = extract<63:56>(v7218)
  t663 = extract<55:48>(v7218)
  t664 = extract<47:40>(v7218)
  t665 = extract<39:32>(v7218)
  t666 = extract<31:24>(v7217)
  t667 = extract<23:16>(v7217)
  t668 = extract<15:8>(v7217)
  t669 = extract<63:56>(v7289)
  t670 = extract<55:48>(v7289)
  t671 = extract<47:40>(v7289)
  t672 = extract<39:32>(v7289)
  t673 = extract<31:24>(v7289)
  t674 = extract<23:16>(v7289)
  t675 = extract<15:8>(v7289)
  t676 = extract<63:56>(v7347)
  t677 = extract<55:48>(v7347)
  t678 = extract<47:40>(v7347)
  t679 = extract<39:32>(v7347)
  t680 = extract<31:24>(v7347)
  t681 = extract<23:16>(v7347)
  t682 = extract<15:8>(v7347)
  t683 = (extract<31:0>(v7687) & 0x1)
  t684 = extract<63:56>(v7747)
  t685 = extract<55:48>(v7747)
  t686 = extract<47:40>(v7747)
  t687 = extract<39:32>(v7747)
  t688 = extract<31:24>(v7746)
  t689 = extract<23:16>(v7746)
  t690 = extract<15:8>(v7746)
  t691 = extract<63:56>(v7881)
  t692 = extract<55:48>(v7881)
  t693 = extract<47:40>(v7881)
  t694 = extract<39:32>(v7881)
  t695 = extract<31:24>(v7881)
  t696 = extract<23:16>(v7881)
  t697 = extract<15:8>(v7881)
  t698 = extract<31:0>(v2864)
  t699 = extract<63:56>(v8309)
  t700 = extract<55:48>(v8309)
  t701 = extract<47:40>(v8309)
  t702 = extract<39:32>(v8309)
  t703 = extract<31:24>(v8309)
  t704 = extract<23:16>(v8309)
  t705 = extract<15:8>(v8309)
  t706 = extract<63:56>(v8346)
  t707 = extract<55:48>(v8346)
  t708 = extract<47:40>(v8346)
  t709 = extract<39:32>(v8346)
  t710 = extract<31:24>(v8346)
  t711 = extract<23:16>(v8346)
  t712 = extract<15:8>(v8346)
  t713 = extract<63:56>(v8510)
  t714 = extract<55:48>(v8510)
  t715 = extract<47:40>(v8510)
  t716 = extract<39:32>(v8510)
  t717 = extract<31:24>(v8510)
  t718 = extract<23:16>(v8510)
  t719 = extract<15:8>(v8510)
  t720 = extract<63:56>(v8901)
  t721 = extract<55:48>(v8901)
  t722 = extract<47:40>(v8901)
  t723 = extract<39:32>(v8901)
  t724 = extract<31:24>(v8901)
  t725 = extract<23:16>(v8901)
  t726 = extract<15:8>(v8901)
  t727 = extract<63:56>(v8298)
  t728 = extract<55:48>(v8298)
  t729 = extract<47:40>(v8298)
  t730 = extract<39:32>(v8298)
  t731 = extract<31:24>(v8298)
  t732 = extract<23:16>(v8298)
  t733 = extract<15:8>(v8298)
  t734 = extract<63:56>(v8973)
  t735 = extract<55:48>(v8973)
  t736 = extract<47:40>(v8973)
  t737 = extract<39:32>(v8973)
  t738 = extract<31:24>(v8973)
  t739 = extract<23:16>(v8973)
  t740 = extract<15:8>(v8973)
  t741 = extract<63:56>(v9099)
  t742 = extract<55:48>(v9099)
  t743 = extract<47:40>(v9099)
  t744 = extract<39:32>(v9099)
  t745 = extract<31:24>(v9099)
  t746 = extract<23:16>(v9099)
  t747 = extract<15:8>(v9099)
  t748 = extract<31:0>(v9127)
  t749 = (v9129 >> 0x5)
  t750 = extract<31:0>(v9120)
  t751 = ((extract<7:0>((v4014 + v4019)) & 0x1f) - (extract<7:0>(v4019) & 0x1f))
  t752 = ((extract<7:0>((v4014 + v4019)) & 0x1f) - ((extract<7:0>((v4014 + v4019)) - extract<7:0>(v4019)) & 0x1f))
  t753 = ((((extract<7:0>(v9132) + zext<?>(v9154)) - (extract<7:0>(v9132) + zext<?>(v9172))) << 0x5) | ((extract<7:0>((v4014 + v4019)) - extract<7:0>(v4019)) & 0x1f))
  t754 = zext<?>(v9211)
  t755 = extract<63:56>(v9368)
  t756 = extract<55:48>(v9368)
  t757 = extract<47:40>(v9368)
  t758 = extract<39:32>(v9368)
  t759 = extract<31:24>(v9368)
  t760 = extract<23:16>(v9368)
  t761 = extract<15:8>(v9368)
  t762 = extract<63:56>(v9401)
  t763 = extract<55:48>(v9401)
  t764 = extract<47:40>(v9401)
  t765 = extract<39:32>(v9401)
  t766 = extract<31:24>(v9401)
  t767 = extract<23:16>(v9401)
  t768 = extract<15:8>(v9401)
  t769 = extract<63:56>(v9416)
  t770 = extract<55:48>(v9416)
  t771 = extract<47:40>(v9416)
  t772 = extract<39:32>(v9416)
  t773 = extract<31:24>(v9416)
  t774 = extract<23:16>(v9416)
  t775 = extract<15:8>(v9416)
  t776 = extract<63:56>(v9516)
  t777 = extract<55:48>(v9516)
  t778 = extract<47:40>(v9516)
  t779 = extract<39:32>(v9516)
  t780 = extract<31:24>(v9516)
  t781 = extract<23:16>(v9516)
  t782 = extract<15:8>(v9516)
  t783 = extract<63:56>(v9850)
  t784 = extract<55:48>(v9850)
  t785 = extract<47:40>(v9850)
  t786 = extract<39:32>(v9850)
  t787 = extract<31:24>(v9850)
  t788 = extract<23:16>(v9850)
  t789 = extract<15:8>(v9850)
  t790 = extract<63:56>(v9863)
  t791 = extract<55:48>(v9863)
  t792 = extract<47:40>(v9863)
  t793 = extract<39:32>(v9863)
  t794 = extract<31:24>(v9863)
  t795 = extract<23:16>(v9863)
  t796 = extract<15:8>(v9863)
  t797 = extract<63:56>(v9876)
  t798 = extract<55:48>(v9876)
  t799 = extract<47:40>(v9876)
  t800 = extract<39:32>(v9876)
  t801 = extract<31:24>(v9876)
  t802 = extract<23:16>(v9876)
  t803 = extract<15:8>(v9876)
  t804 = extract<63:56>(v9889)
  t805 = extract<55:48>(v9889)
  t806 = extract<47:40>(v9889)
  t807 = extract<39:32>(v9889)
  t808 = extract<31:24>(v9889)
  t809 = extract<23:16>(v9889)
  t810 = extract<15:8>(v9889)
  t811 = extract<63:56>(v9902)
  t812 = extract<55:48>(v9902)
  t813 = extract<47:40>(v9902)
  t814 = extract<39:32>(v9902)
  t815 = extract<31:24>(v9902)
  t816 = extract<23:16>(v9902)
  t817 = extract<15:8>(v9902)
  t818 = extract<63:56>(v9926)
  t819 = extract<55:48>(v9926)
  t820 = extract<47:40>(v9926)
  t821 = extract<39:32>(v9926)
  t822 = extract<31:24>(v9926)
  t823 = extract<23:16>(v9926)
  t824 = extract<15:8>(v9926)
  t825 = extract<63:56>(v9941)
  t826 = extract<55:48>(v9941)
  t827 = extract<47:40>(v9941)
  t828 = extract<39:32>(v9941)
  t829 = extract<31:24>(v9941)
  t830 = extract<23:16>(v9941)
  t831 = extract<15:8>(v9941)
  t832 = extract<63:56>(v10096)
  t833 = extract<55:48>(v10096)
  t834 = extract<47:40>(v10096)
  t835 = extract<39:32>(v10096)
  t836 = extract<31:24>(v10096)
  t837 = extract<23:16>(v10096)
  t838 = extract<15:8>(v10096)
  t839 = extract<63:56>(v10252)
  t840 = extract<55:48>(v10252)
  t841 = extract<47:40>(v10252)
  t842 = extract<31:24>(v10252)
  t843 = extract<23:16>(v10252)
  t844 = extract<15:8>(v10252)
  t845 = extract<63:56>(v10505)
  t846 = extract<55:48>(v10505)
  t847 = extract<47:40>(v10505)
  t848 = extract<31:24>(v10505)
  t849 = extract<23:16>(v10505)
  t850 = extract<15:8>(v10505)
  t851 = extract<63:56>(v10787)
  t852 = extract<55:48>(v10787)
  t853 = extract<47:40>(v10787)
  t854 = extract<39:32>(v10787)
  t855 = extract<31:24>(v10787)
  t856 = extract<23:16>(v10787)
  t857 = extract<15:8>(v10787)
  t858 = extract<63:56>(v10781)
  t859 = extract<55:48>(v10781)
  t860 = extract<47:40>(v10781)
  t861 = extract<31:24>(v10781)
  t862 = extract<23:16>(v10781)
  t863 = extract<15:8>(v10781)
  t864 = extract<63:56>(v10757)
  t865 = extract<55:48>(v10757)
  t866 = extract<47:40>(v10757)
  t867 = extract<31:24>(v10757)
  t868 = extract<23:16>(v10757)
  t869 = extract<15:8>(v10757)
  t870 = extract<63:56>(v10779)
  t871 = extract<55:48>(v10779)
  t872 = extract<47:40>(v10779)
  t873 = extract<31:24>(v10779)
  t874 = extract<23:16>(v10779)
  t875 = extract<15:8>(v10779)
  t876 = extract<63:56>(v10765)
  t877 = extract<55:48>(v10765)
  t878 = extract<47:40>(v10765)
  t879 = extract<39:32>(v10765)
  t880 = extract<31:24>(v10765)
  t881 = extract<23:16>(v10765)
  t882 = extract<15:8>(v10765)
  t883 = extract<63:56>(v10797)
  t884 = extract<55:48>(v10797)
  t885 = extract<47:40>(v10797)
  t886 = extract<39:32>(v10797)
  t887 = extract<31:24>(v10797)
  t888 = extract<23:16>(v10797)
  t889 = extract<15:8>(v10797)
  t890 = extract<63:56>(v10795)
  t891 = extract<55:48>(v10795)
  t892 = extract<47:40>(v10795)
  t893 = extract<39:32>(v10795)
  t894 = extract<31:24>(v10795)
  t895 = extract<23:16>(v10795)
  t896 = extract<15:8>(v10795)
  t897 = extract<31:24>(v10751)
  t898 = extract<23:16>(v10751)
  t899 = extract<15:8>(v10751)
  t900 = extract<7:0>(v10751)
  t901 = extract<31:0>(v10751)
  t902 = extract<63:56>(v10801)
  t903 = extract<55:48>(v10801)
  t904 = extract<47:40>(v10801)
  t905 = extract<39:32>(v10801)
  t906 = extract<31:24>(v10801)
  t907 = extract<23:16>(v10801)
  t908 = extract<15:8>(v10801)
  t909 = extract<31:24>(v10745)
  t910 = extract<23:16>(v10745)
  t911 = extract<15:8>(v10745)
  t912 = extract<7:0>(v10745)
  t913 = extract<31:0>(v10745)
  t914 = extract<63:56>(v12217)
  t915 = extract<55:48>(v12217)
  t916 = extract<47:40>(v12217)
  t917 = extract<39:32>(v12217)
  t918 = extract<31:24>(v12217)
  t919 = extract<23:16>(v12217)
  t920 = extract<15:8>(v12217)
  t921 = (v12332 - v11396)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141724a84: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406459b8: mov rbp, rsp
    rbp = v2803;

    // 0x1406459c2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1406459cd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406459d9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1406459e5: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1406459ee: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x1406459f6: mov r13, qword ptr [r12 + 0x1ac]
    r13 = v2764;

    // 0x140645a1d: mov rdi, rdx
    rdi = v2907;

    // 0x140645a27: mov rax, rdx
    rax = v2911;

    // 0x140645a2a: mov r10, rdx
    r10 = v2911;

    // 0x140645a2d: sub rax, r15
    rax = t1;

    // 0x140645a30: mov rdx, rax
    rdx = v2917;

    // 0x140645a33: sub rdx, rcx
    rdx = t2;

    // 0x140645a40: add rsi, rdx
    rsi = t3;

    // 0x140645a43: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140645a52: imul rsi, rdi
    rsi = v2937;

    // 0x140645a5a: add rcx, r15
    rcx = t4;

    // 0x140645a5d: add rcx, rsi
    rcx = t5;

    // 0x140645a60: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140645a6f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140645a7e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140645a8d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140645a99: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140645ab7: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140645ac3: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140645acf: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140645aed: mov rdx, qword ptr [r12 + 0x1a4]
    rdx = v2749;

    // 0x140645b03: mov cl, byte ptr [rdx + rcx]
    rcx = t6;

    // 0x140645b17: mov rdx, rax
    rdx = v2917;

    // 0x140645b1a: sub rdx, rcx
    rdx = t7;

    // 0x140645b27: add rsi, rdx
    rsi = t8;

    // 0x140645b2a: imul rsi, rdi
    rsi = v3168;

    // 0x140645b2e: add rcx, r15
    rcx = t9;

    // 0x140645b31: add rcx, rsi
    rcx = t10;

    // 0x140645b56: sub rax, rcx
    rax = t11;

    // 0x140645b63: add rdx, rax
    rdx = t12;

    // 0x140645b66: imul rdx, rdi
    rdx = v3230;

    // 0x140645b8e: sub rax, rdx
    rax = t13;

    // 0x140645b9b: add rsi, rax
    rsi = t14;

    // 0x140645b9e: add rcx, r15
    rcx = t15;

    // 0x140645ba1: add rcx, rdx
    rcx = t16;

    // 0x140645ba4: imul rsi, r8
    rsi = v3288;

    // 0x140645ba8: add rcx, rsi
    rcx = t17;

    // 0x140645bb8: mov rdi, r15
    rdi = v2877;

    // 0x140645bbf: sub rdi, r10
    rdi = t18;

    // 0x140645bcf: add rdx, rdi
    rdx = t19;

    // 0x140645be0: mov r10, rax
    r10 = v3326;

    // 0x140645be3: mov r11, rax
    r11 = v3326;

    // 0x140645be6: xor r10, rsi
    r10 = v3377;

    // 0x140645bed: mov rcx, r10
    rcx = v3390;

    // 0x140645bf4: mov r9, r10
    r9 = v3390;

    // 0x140645c08: add rax, rdx
    rax = t20;

    // 0x140645c1c: mov r10, r11
    r10 = v3381;

    // 0x140645c1f: mov rbx, r11
    rbx = v3381;

    // 0x140645c22: xor r10, rsi
    r10 = v3440;

    // 0x140645c29: mov rcx, r10
    rcx = v3453;

    // 0x140645c30: mov rdx, r10
    rdx = v3453;

    // 0x140645c62: xor r11, r10
    r11 = v3509;

    // 0x140645c69: mov rcx, r11
    rcx = v3529;

    // 0x140645c70: mov r9, r11
    r9 = v3529;

    // 0x140645c8e: mov r11, rbx
    r11 = v3444;

    // 0x140645c91: xor r11, r10
    r11 = v3576;

    // 0x140645c98: mov rcx, r11
    rcx = v3587;

    // 0x140645c9f: mov rbx, r11
    rbx = v3587;

    // 0x140645cb6: or rcx, rsi
    rcx = v3502;

    // 0x140645cd0: imul rax, r8
    rax = v3421;

    // 0x140645cd8: or rdx, rcx
    rdx = v3625;

    // 0x140645cf3: add rax, rdi
    rax = t21;

    // 0x140645d00: add r14, rax
    r14 = t22;

    // 0x140645d0a: sub r15, rax
    r15 = t23;

    // 0x140645d1a: add rsi, r15
    rsi = t24;

    // 0x140645d27: mov r11, qword ptr [rbp - 0x110]
    r11 = v3198;

    // 0x140645d2e: mov r10, r11
    r10 = v3743;

    // 0x140645d31: xor r10, r9
    r10 = v3741;

    // 0x140645d38: mov rcx, r10
    rcx = v3754;

    // 0x140645d3f: mov rdx, r10
    rdx = v3754;

    // 0x140645d46: shr rdx, cl
    rdx = v3769;

    // 0x140645d53: add rdi, rsi
    rdi = t25;

    // 0x140645d67: mov r10, r11
    r10 = v3743;

    // 0x140645d6a: xor r10, r9
    r10 = v3804;

    // 0x140645d71: mov rcx, r10
    rcx = v3815;

    // 0x140645d78: mov rsi, r10
    rsi = v3815;

    // 0x140645d96: mov r10, r11
    r10 = v3743;

    // 0x140645d99: mov rbx, r11
    rbx = v3743;

    // 0x140645d9c: xor r10, r9
    r10 = v3862;

    // 0x140645da3: mov rcx, r10
    rcx = v3875;

    // 0x140645daa: mov r11, r10
    r11 = v3875;

    // 0x140645dd8: or rsi, rcx
    rsi = v3906;

    // 0x140645de5: mov r10, rbx
    r10 = v3866;

    // 0x140645de8: xor r10, r9
    r10 = v3947;

    // 0x140645def: mov rcx, r10
    rcx = v3958;

    // 0x140645df6: mov r11, r10
    r11 = v3958;

    // 0x140645dfd: shr r11, cl
    r11 = v3973;

    // 0x140645e17: mov r9, qword ptr [rbp - 0x70]
    r9 = v3134;

    // 0x140645e1b: mov edx, r9d
    rdx = t26;

    // 0x140645e1e: mov r11, qword ptr [rbp - 0x68]
    r11 = v3067;

    // 0x140645e22: or dl, r11b
    rdx = t27;

    // 0x140645e25: lea r10d, [r9 + r11]
    r10 = t28;

    // 0x140645e29: mov ebx, r10d
    rbx = t28;

    // 0x140645e2c: sub r10b, dl
    r10 = t29;

    // 0x140645e2f: imul r14, r8
    r14 = v3706;

    // 0x140645e33: mov edx, r11d
    rdx = t30;

    // 0x140645e36: and dl, 0x1f
    rdx = t31;

    // 0x140645e3c: and bl, 0x1f
    rbx = t32;

    // 0x140645e42: or rcx, rsi
    rcx = v3940;

    // 0x140645e48: lea edx, [rcx + r10]
    rdx = t33;

    // 0x140645e4c: or cl, r10b
    rcx = t34;

    // 0x140645e4f: mov ebx, edx
    rbx = t33;

    // 0x140645e51: sub dl, cl
    rdx = t35;

    // 0x140645e53: and bl, 0x1f
    rbx = t36;

    // 0x140645e56: and r10b, 0x1f
    r10 = t37;

    // 0x140645e67: and dl, 0x1f
    rdx = t35;

    // 0x140645e6c: sbb cl, 0
    rcx = t38;

    // 0x140645e6f: shl cl, 5
    rcx = t39;

    // 0x140645e72: or cl, dl
    rcx = t39;

    // 0x140645e74: movzx ecx, cl
    rcx = t40;

    // 0x140645e81: mov r9, rcx
    r9 = v4173;

    // 0x140645e84: mov r11, rcx
    r11 = v4173;

    // 0x140645e87: xor r9, rsi
    r9 = t41;

    // 0x140645e8a: imul r9, rsi
    r9 = t42;

    // 0x140645e8e: mov rcx, r9
    rcx = v4188;

    // 0x140645e91: shr rcx, 0x3c
    rcx = t43;

    // 0x140645e95: mov rdx, r9
    rdx = v4188;

    // 0x140645e98: shr rdx, 0x20
    rdx = t44;

    // 0x140645e9c: shr rdx, cl
    rdx = t45;

    // 0x140645e9f: xor rdx, r9
    rdx = t46;

    // 0x140645eac: mov r10, r11
    r10 = v4179;

    // 0x140645eaf: xor r10, r9
    r10 = t47;

    // 0x140645eb2: imul r10, r9
    r10 = t48;

    // 0x140645eb6: mov rcx, r10
    rcx = v4235;

    // 0x140645eb9: shr rcx, 0x3c
    rcx = t49;

    // 0x140645ebd: mov rax, r10
    rax = v4235;

    // 0x140645ec0: shr rax, 0x20
    rax = t50;

    // 0x140645ec4: shr rax, cl
    rax = t51;

    // 0x140645ec7: imul rdx, rsi
    rdx = t52;

    // 0x140645ecb: xor rax, r10
    rax = t53;

    // 0x140645ece: imul rax, r9
    rax = t54;

    // 0x140645ed2: xor rdx, rax
    rdx = t55;

    // 0x140645ee1: xor rsi, rdx
    rsi = t56;

    // 0x140645ee4: setne cl
    rcx = t57;

    // 0x140645ef9: mov r9, r11
    r9 = v4179;

    // 0x140645efc: xor r9, rdx
    r9 = t58;

    // 0x140645eff: imul r9, rdx
    r9 = t59;

    // 0x140645f03: mov rcx, r9
    rcx = v4337;

    // 0x140645f06: shr rcx, 0x3c
    rcx = t60;

    // 0x140645f0a: mov r10, r9
    r10 = v4337;

    // 0x140645f0d: shr r10, 0x20
    r10 = t61;

    // 0x140645f11: shr r10, cl
    r10 = t62;

    // 0x140645f14: xor r10, r9
    r10 = t63;

    // 0x140645f17: imul r10, rdx
    r10 = t64;

    // 0x140645f1b: xor r10, rax
    r10 = t65;

    // 0x140645f2e: xor rcx, r10
    rcx = t66;

    // 0x140645f31: setne dl
    rdx = t67;

    // 0x140645f3d: or rcx, rsi
    rcx = t68;

    // 0x140645f40: sete dl
    rdx = t69;

    // 0x140645f4d: mov r9, r11
    r9 = v4179;

    // 0x140645f50: xor r9, rsi
    r9 = t70;

    // 0x140645f53: imul r9, rsi
    r9 = t71;

    // 0x140645f57: mov rcx, r9
    rcx = v4451;

    // 0x140645f5a: shr rcx, 0x3c
    rcx = t72;

    // 0x140645f5e: mov r10, r9
    r10 = v4451;

    // 0x140645f61: shr r10, 0x20
    r10 = t73;

    // 0x140645f65: shr r10, cl
    r10 = t74;

    // 0x140645f68: xor r10, r9
    r10 = t75;

    // 0x140645f6b: imul r10, rsi
    r10 = t76;

    // 0x140645f6f: xor r10, rax
    r10 = t77;

    // 0x140645f81: setne sil
    rsi = t78;

    // 0x140645f91: sete cl
    rcx = t79;

    // 0x140645f94: and ecx, edx
    rcx = t80;

    // 0x140645f96: imul rdi, rcx
    rdi = t81;

    // 0x140645f9a: mov rsi, rcx
    rsi = v4533;

    // 0x140645fa8: mov rax, r9
    rax = v4557;

    // 0x140645fb5: mov rcx, rax
    rcx = v4563;

    // 0x140645fb8: mov r11, rax
    r11 = v4563;

    // 0x140645fc2: sub rcx, rdi
    rcx = t82;

    // 0x140645fd2: add rdx, r15
    rdx = t83;

    // 0x140645fd5: sub rdx, rdi
    rdx = t84;

    // 0x140645fd8: lea rax, [rdi + r8]
    rax = t85;

    // 0x140645fdc: mov r10, qword ptr [rbp - 0x10]
    r10 = v2909;

    // 0x140645fe0: imul rcx, r10
    rcx = v4586;

    // 0x140645fe4: add rax, rcx
    rax = t86;

    // 0x140645fe7: sub rdx, rcx
    rdx = t87;

    // 0x140645ff4: add rcx, rdx
    rcx = t88;

    // 0x140645ffb: mov rbx, r9
    rbx = v4557;

    // 0x140646005: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3259;

    // 0x140646009: imul rcx, rdi
    rcx = v4645;

    // 0x140646024: add rax, qword ptr [rbp - 0x48]
    rax = t89;

    // 0x140646032: add r14, rax
    r14 = t90;

    // 0x140646042: add rax, r15
    rax = t91;

    // 0x14064604f: add rcx, rax
    rcx = t92;

    // 0x14064605f: add rdx, r15
    rdx = t93;

    // 0x140646062: imul rcx, rsi
    rcx = t94;

    // 0x140646066: mov rsi, r11
    rsi = v4573;

    // 0x140646069: sub rsi, rcx
    rsi = t95;

    // 0x14064606c: sub rdx, rcx
    rdx = t96;

    // 0x14064606f: lea r11, [rcx + r8]
    r11 = t97;

    // 0x140646073: imul rsi, r10
    rsi = v4764;

    // 0x140646077: add r11, rsi
    r11 = t98;

    // 0x14064607a: sub rdx, rsi
    rdx = t99;

    // 0x14064608e: add r12, rdx
    r12 = t100;

    // 0x14064609e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2989;

    // 0x1406460c2: add rax, qword ptr [rbp - 0x28]
    rax = t101;

    // 0x1406460d3: add rax, rcx
    rax = t102;

    // 0x140646118: imul r14, rdi
    r14 = v4706;

    // 0x140646120: imul r12, rdi
    r12 = v4815;

    // 0x140646124: imul r9, rdi
    r9 = v4852;

    // 0x140646128: imul r15, rdi
    r15 = v4928;

    // 0x14064612c: imul rdx, rdi
    rdx = v4955;

    // 0x140646137: mov r13, rdi
    r13 = v4668;

    // 0x140646176: mov rdi, rsi
    rdi = v5092;

    // 0x14064617d: or r8, rdi
    r8 = v5102;

    // 0x140646194: mov rax, qword ptr [rbp - 0x28]
    rax = v4879;

    // 0x1406461a3: seta al
    rax = t103;

    // 0x1406461c5: or r8, rax
    r8 = v5205;

    // 0x1406461d2: mov r11, qword ptr [rbp - 0x78]
    r11 = v2879;

    // 0x1406461e9: imul r9, r13
    r9 = v5249;

    // 0x1406461ed: mov rdi, rsi
    rdi = v5152;

    // 0x140646214: mov rdx, rsi
    rdx = v5152;

    // 0x14064621b: mov rax, rsi
    rax = v5152;

    // 0x140646237: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3080;

    // 0x14064625f: mov rbx, rdi
    rbx = v5261;

    // 0x1406462a8: mov rax, qword ptr [rbp - 0xa0]
    rax = v4981;

    // 0x140646308: mov r15, qword ptr [rbp - 0x30]
    r15 = v3259;

    // 0x14064630c: imul rcx, r15
    rcx = v5644;

    // 0x14064634b: imul rcx, r15
    rcx = v5707;

    // 0x140646370: imul rcx, r15
    rcx = v5768;

    // 0x140646384: mov rax, qword ptr [rbp - 0xf0]
    rax = v2989;

    // 0x1406463a2: mov rsi, r11
    rsi = v5230;

    // 0x1406463c5: mov r10, qword ptr [rbp - 0x80]
    r10 = v4533;

    // 0x1406463c9: imul rdx, r10
    rdx = t104;

    // 0x1406463cd: mov rax, rdi
    rax = v5806;

    // 0x1406463d0: add rax, rdx
    rax = t105;

    // 0x1406463d3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4563;

    // 0x1406463da: sub rdi, rdx
    rdi = t106;

    // 0x1406463dd: sub rcx, rdx
    rcx = t107;

    // 0x1406463e0: mov r12, qword ptr [rbp - 0x10]
    r12 = v2909;

    // 0x1406463e4: imul rdi, r12
    rdi = v5880;

    // 0x1406463e8: add rax, rdi
    rax = t108;

    // 0x1406463f2: sub rcx, rdi
    rcx = t109;

    // 0x1406463ff: add rax, rcx
    rax = t110;

    // 0x140646402: mov r11, rax
    r11 = v5931;

    // 0x14064641f: mov rbx, rsi
    rbx = v5825;

    // 0x140646446: mov rdi, rcx
    rdi = v5989;

    // 0x140646449: imul rdx, r15
    rdx = v5971;

    // 0x140646457: mov r8, qword ptr [rbp - 0x60]
    r8 = v4179;

    // 0x14064645b: xor r8, rsi
    r8 = t111;

    // 0x14064645e: imul r8, rsi
    r8 = t112;

    // 0x140646462: mov rcx, r8
    rcx = v6014;

    // 0x140646465: shr rcx, 0x3c
    rcx = t113;

    // 0x140646469: mov rax, r8
    rax = v6014;

    // 0x14064646c: shr rax, 0x20
    rax = t114;

    // 0x140646470: shr rax, cl
    rax = t115;

    // 0x14064647d: xor rax, r8
    rax = t116;

    // 0x140646480: imul rax, rsi
    rax = t117;

    // 0x140646484: xor rax, qword ptr [rbp - 0x40]
    rax = t118;

    // 0x140646492: mov r13, qword ptr [rbp - 0x38]
    r13 = v2864;

    // 0x140646496: mov r8, r13
    r8 = v6082;

    // 0x140646499: xor r8, rdi
    r8 = t119;

    // 0x14064649c: imul r8, rdi
    r8 = t120;

    // 0x1406464a0: mov rcx, r8
    rcx = v6093;

    // 0x1406464a3: shr rcx, 0x3c
    rcx = t121;

    // 0x1406464a7: mov rsi, r8
    rsi = v6093;

    // 0x1406464aa: shr rsi, 0x20
    rsi = t122;

    // 0x1406464ae: shr rsi, cl
    rsi = t123;

    // 0x1406464bb: add rdx, rax
    rdx = t124;

    // 0x1406464be: xor rsi, r8
    rsi = t125;

    // 0x1406464c1: imul rsi, rdi
    rsi = t126;

    // 0x1406464c5: mov rdi, r13
    rdi = v6082;

    // 0x1406464d2: xor rdi, r8
    rdi = t127;

    // 0x1406464d5: imul rdi, r8
    rdi = t128;

    // 0x1406464d9: mov rcx, rdi
    rcx = v6154;

    // 0x1406464dc: shr rcx, 0x3c
    rcx = t129;

    // 0x1406464e0: mov rax, rdi
    rax = v6154;

    // 0x1406464e3: shr rax, 0x20
    rax = t130;

    // 0x1406464e7: shr rax, cl
    rax = t131;

    // 0x1406464ea: xor rax, rdi
    rax = t132;

    // 0x1406464ed: imul rax, r8
    rax = t133;

    // 0x1406464f1: xor rsi, rax
    rsi = t134;

    // 0x1406464f4: mov rdi, r13
    rdi = v6082;

    // 0x140646501: xor rdi, r8
    rdi = t135;

    // 0x140646504: imul rdi, r8
    rdi = t136;

    // 0x140646508: mov rcx, rdi
    rcx = v6212;

    // 0x14064650b: shr rcx, 0x3c
    rcx = t137;

    // 0x14064650f: mov r9, rdi
    r9 = v6212;

    // 0x140646512: shr r9, 0x20
    r9 = t138;

    // 0x140646516: shr r9, cl
    r9 = t139;

    // 0x140646523: xor rcx, rsi
    rcx = t140;

    // 0x140646526: xor r9, rdi
    r9 = t141;

    // 0x140646529: imul r9, r8
    r9 = t142;

    // 0x14064652d: xor r9, rax
    r9 = t143;

    // 0x14064653a: xor rdi, r9
    rdi = t144;

    // 0x14064653d: imul r11, r15
    r11 = v5939;

    // 0x140646548: imul rdx, r10
    rdx = t145;

    // 0x14064654e: or rdi, rcx
    rdi = t146;

    // 0x140646551: sete sil
    rsi = t147;

    // 0x140646555: mov rdi, r13
    rdi = v6082;

    // 0x140646562: xor rdi, r8
    rdi = t148;

    // 0x140646565: imul rdi, r8
    rdi = t149;

    // 0x140646569: mov rcx, rdi
    rcx = v6323;

    // 0x14064656c: shr rcx, 0x3c
    rcx = t150;

    // 0x140646570: mov r9, rdi
    r9 = v6323;

    // 0x140646573: shr r9, 0x20
    r9 = t151;

    // 0x140646577: shr r9, cl
    r9 = t152;

    // 0x14064657a: xor r9, rdi
    r9 = t153;

    // 0x14064657d: imul r9, r8
    r9 = t154;

    // 0x140646581: xor r9, rax
    r9 = t155;

    // 0x140646596: sete cl
    rcx = t156;

    // 0x140646599: and ecx, esi
    rcx = t157;

    // 0x14064659b: mov r8, rcx
    r8 = v6385;

    // 0x1406465a2: mov rsi, r13
    rsi = v6082;

    // 0x1406465af: xor rsi, rdi
    rsi = t158;

    // 0x1406465b2: imul rsi, rdi
    rsi = t159;

    // 0x1406465b6: mov rcx, rsi
    rcx = v6416;

    // 0x1406465b9: shr rcx, 0x3c
    rcx = t160;

    // 0x1406465bd: mov r9, rsi
    r9 = v6416;

    // 0x1406465c0: shr r9, 0x20
    r9 = t161;

    // 0x1406465c4: shr r9, cl
    r9 = t162;

    // 0x1406465c7: xor r9, rsi
    r9 = t163;

    // 0x1406465ca: imul r9, rdi
    r9 = t164;

    // 0x1406465ce: xor r9, rax
    r9 = t165;

    // 0x1406465d8: mov rcx, r9
    rcx = v6456;

    // 0x1406465db: sub rcx, rdx
    rcx = t166;

    // 0x1406465e8: add rax, rcx
    rax = t167;

    // 0x1406465eb: imul rax, r8
    rax = t168;

    // 0x1406465ef: add rax, rdx
    rax = t169;

    // 0x1406465fc: mov r11, qword ptr [rbp - 0x18]
    r11 = v3119;

    // 0x140646600: mov r8, r11
    r8 = v6508;

    // 0x14064660a: mov rcx, r8
    rcx = v6519;

    // 0x140646611: mov rdx, r8
    rdx = v6519;

    // 0x140646625: mov r10, r11
    r10 = v6508;

    // 0x14064662f: mov rcx, r10
    rcx = v6559;

    // 0x140646636: mov rdi, r10
    rdi = v6559;

    // 0x140646668: mov r8, r11
    r8 = v6508;

    // 0x140646672: mov rcx, r8
    rcx = v6637;

    // 0x140646679: mov r9, r8
    r9 = v6637;

    // 0x1406466ae: sub rdx, rax
    rdx = t170;

    // 0x1406466b1: imul rdx, r8
    rdx = v6715;

    // 0x1406466c5: mov r8, r11
    r8 = v6508;

    // 0x1406466cf: mov rcx, r8
    rcx = v6747;

    // 0x1406466d6: mov r9, r8
    r9 = v6747;

    // 0x140646704: mov r9, r8
    r9 = v6820;

    // 0x140646711: mov r10, r11
    r10 = v6508;

    // 0x14064671b: mov rcx, r10
    rcx = v6835;

    // 0x140646722: mov r11, r10
    r11 = v6835;

    // 0x140646729: shr r11, cl
    r11 = v6850;

    // 0x140646733: mov rbx, r9
    rbx = v6866;

    // 0x14064674b: mov rsi, r11
    rsi = v6897;

    // 0x14064674e: sub rsi, rax
    rsi = t171;

    // 0x140646751: sub rsi, rdx
    rsi = t172;

    // 0x140646754: mov rdi, r13
    rdi = v6082;

    // 0x140646761: xor rdi, r9
    rdi = t173;

    // 0x140646764: imul rdi, r9
    rdi = t174;

    // 0x140646768: mov rcx, rdi
    rcx = v6944;

    // 0x14064676b: shr rcx, 0x3c
    rcx = t175;

    // 0x14064676f: mov r8, rdi
    r8 = v6944;

    // 0x140646772: shr r8, 0x20
    r8 = t176;

    // 0x140646776: shr r8, cl
    r8 = t177;

    // 0x140646783: add r14, rsi
    r14 = t178;

    // 0x140646786: xor r8, rdi
    r8 = t179;

    // 0x140646789: imul r8, r9
    r8 = t180;

    // 0x14064678d: mov rsi, r13
    rsi = v6082;

    // 0x14064679a: xor rsi, r9
    rsi = t181;

    // 0x14064679d: imul rsi, r9
    rsi = t182;

    // 0x1406467a1: mov rcx, rsi
    rcx = v7005;

    // 0x1406467a4: shr rcx, 0x3c
    rcx = t183;

    // 0x1406467a8: mov rdi, rsi
    rdi = v7005;

    // 0x1406467ab: shr rdi, 0x20
    rdi = t184;

    // 0x1406467af: shr rdi, cl
    rdi = t185;

    // 0x1406467b2: xor rdi, rsi
    rdi = t186;

    // 0x1406467b5: imul rdi, r9
    rdi = t187;

    // 0x1406467b9: xor r8, rdi
    r8 = t188;

    // 0x1406467c6: xor rsi, r8
    rsi = t189;

    // 0x1406467c9: mov r9, r13
    r9 = v6082;

    // 0x1406467d6: xor r9, r10
    r9 = t190;

    // 0x1406467d9: imul r9, r10
    r9 = t191;

    // 0x1406467dd: mov rcx, r9
    rcx = v7072;

    // 0x1406467e0: shr rcx, 0x3c
    rcx = t192;

    // 0x1406467e4: mov r8, r9
    r8 = v7072;

    // 0x1406467e7: shr r8, 0x20
    r8 = t193;

    // 0x1406467eb: shr r8, cl
    r8 = t194;

    // 0x1406467ee: xor r8, r9
    r8 = t195;

    // 0x1406467f1: imul r8, r10
    r8 = t196;

    // 0x1406467f5: xor r8, rdi
    r8 = t197;

    // 0x1406467f8: mov r9, r13
    r9 = v6082;

    // 0x140646805: xor r9, r10
    r9 = t198;

    // 0x140646808: imul r9, r10
    r9 = t199;

    // 0x14064680c: mov rcx, r9
    rcx = v7130;

    // 0x14064680f: shr rcx, 0x3c
    rcx = t200;

    // 0x140646813: mov r11, r9
    r11 = v7130;

    // 0x140646816: shr r11, 0x20
    r11 = t201;

    // 0x14064681a: shr r11, cl
    r11 = t202;

    // 0x140646827: xor rcx, r8
    rcx = t203;

    // 0x14064682a: or rcx, rsi
    rcx = t204;

    // 0x14064682d: xor r11, r9
    r11 = t205;

    // 0x140646830: imul r11, r10
    r11 = t206;

    // 0x140646834: xor r11, rdi
    r11 = t207;

    // 0x140646841: xor rsi, r11
    rsi = t208;

    // 0x140646848: or rsi, rcx
    rsi = t209;

    // 0x140646850: sete cl
    rcx = t210;

    // 0x140646853: and ecx, r12d
    rcx = t211;

    // 0x140646856: mov r9, rcx
    r9 = v7218;

    // 0x14064685d: mov rsi, r13
    rsi = v6082;

    // 0x14064686a: xor rsi, r8
    rsi = t212;

    // 0x14064686d: imul rsi, r8
    rsi = t213;

    // 0x140646871: mov rcx, rsi
    rcx = v7249;

    // 0x140646874: shr rcx, 0x3c
    rcx = t214;

    // 0x140646878: mov r10, rsi
    r10 = v7249;

    // 0x14064687b: shr r10, 0x20
    r10 = t215;

    // 0x14064687f: shr r10, cl
    r10 = t216;

    // 0x140646882: xor r10, rsi
    r10 = t217;

    // 0x140646885: imul r10, r8
    r10 = t218;

    // 0x140646889: xor r10, rdi
    r10 = t219;

    // 0x140646893: mov rcx, r10
    rcx = v7289;

    // 0x140646896: sub rcx, rax
    rcx = t220;

    // 0x140646899: sub rcx, rdx
    rcx = t221;

    // 0x14064689c: sub rcx, r14
    rcx = v7317;

    // 0x1406468a9: add rdi, rcx
    rdi = t222;

    // 0x1406468ac: imul rdi, r9
    rdi = t223;

    // 0x1406468b0: lea rcx, [rdx + r14]
    rcx = v6723;

    // 0x1406468bb: add rcx, rax
    rcx = t224;

    // 0x1406468be: add rcx, rdi
    rcx = t225;

    // 0x1406468cb: sub r9, rcx
    r9 = t226;

    // 0x1406468ce: mov rsi, r13
    rsi = v6082;

    // 0x1406468db: xor rsi, r11
    rsi = t227;

    // 0x1406468de: imul rsi, r11
    rsi = t228;

    // 0x1406468e2: mov rcx, rsi
    rcx = v7397;

    // 0x1406468e5: shr rcx, 0x3c
    rcx = t229;

    // 0x1406468e9: mov r10, rsi
    r10 = v7397;

    // 0x1406468ec: shr r10, 0x20
    r10 = t230;

    // 0x1406468f0: shr r10, cl
    r10 = t231;

    // 0x1406468f3: xor r10, rsi
    r10 = t232;

    // 0x1406468f6: mov rbx, r13
    rbx = v6082;

    // 0x140646903: xor rbx, r12
    rbx = t233;

    // 0x140646906: imul rbx, r12
    rbx = t234;

    // 0x14064690a: mov rcx, rbx
    rcx = v7444;

    // 0x14064690d: shr rcx, 0x3c
    rcx = t235;

    // 0x140646911: mov rsi, rbx
    rsi = v7444;

    // 0x140646914: shr rsi, 0x20
    rsi = t236;

    // 0x140646918: shr rsi, cl
    rsi = t237;

    // 0x14064691b: imul r10, r11
    r10 = t238;

    // 0x14064691f: xor rsi, rbx
    rsi = t239;

    // 0x140646922: imul rsi, r12
    rsi = t240;

    // 0x140646926: xor rsi, r10
    rsi = t241;

    // 0x140646929: mov r11, r13
    r11 = v6082;

    // 0x140646936: xor r11, rbx
    r11 = t242;

    // 0x140646939: imul r11, rbx
    r11 = t243;

    // 0x14064693d: mov rcx, r11
    rcx = v7506;

    // 0x140646940: shr rcx, 0x3c
    rcx = t244;

    // 0x140646944: mov r12, r11
    r12 = v7506;

    // 0x140646947: shr r12, 0x20
    r12 = t245;

    // 0x14064694b: shr r12, cl
    r12 = t246;

    // 0x140646958: xor rcx, rsi
    rcx = t247;

    // 0x14064695b: xor r12, r11
    r12 = t248;

    // 0x14064695e: imul r12, rbx
    r12 = t249;

    // 0x140646962: xor r12, r10
    r12 = t250;

    // 0x14064696f: xor rsi, r12
    rsi = t251;

    // 0x140646972: or rsi, rcx
    rsi = t252;

    // 0x140646975: mov r11, r13
    r11 = v6082;

    // 0x140646982: xor r11, rbx
    r11 = t253;

    // 0x140646985: imul r11, rbx
    r11 = t254;

    // 0x140646989: mov rcx, r11
    rcx = v7589;

    // 0x14064698c: shr rcx, 0x3c
    rcx = t255;

    // 0x140646990: mov r12, r11
    r12 = v7589;

    // 0x140646993: shr r12, 0x20
    r12 = t256;

    // 0x140646997: shr r12, cl
    r12 = t257;

    // 0x14064699a: xor r12, r11
    r12 = t258;

    // 0x14064699d: imul r12, rbx
    r12 = t259;

    // 0x1406469a1: xor r12, r10
    r12 = t260;

    // 0x1406469ae: xor rcx, r12
    rcx = t261;

    // 0x1406469bf: imul r9, r11
    r9 = v7378;

    // 0x1406469c6: or rcx, rsi
    rcx = t262;

    // 0x1406469c9: sete r11b
    r11 = t263;

    // 0x1406469cd: mov r12, r11
    r12 = v7685;

    // 0x1406469d0: mov rsi, r13
    rsi = v6082;

    // 0x1406469dd: xor rsi, r11
    rsi = t264;

    // 0x1406469e0: imul rsi, r11
    rsi = t265;

    // 0x1406469e4: mov rcx, rsi
    rcx = v7700;

    // 0x1406469e7: shr rcx, 0x3c
    rcx = t266;

    // 0x1406469eb: mov rbx, rsi
    rbx = v7700;

    // 0x1406469ee: shr rbx, 0x20
    rbx = t267;

    // 0x1406469f2: shr rbx, cl
    rbx = t268;

    // 0x1406469f5: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5902;

    // 0x1406469fc: mov r8, qword ptr [rbp - 0x90]
    r8 = v6043;

    // 0x140646a03: mov r13, qword ptr [rbp - 0x138]
    r13 = v6277;

    // 0x140646a0f: and r12d, r15d
    r12 = t269;

    // 0x140646a12: xor rbx, rsi
    rbx = t270;

    // 0x140646a15: imul rbx, r11
    rbx = t271;

    // 0x140646a19: xor rbx, r10
    rbx = t272;

    // 0x140646a1c: sub rbx, rax
    rbx = t273;

    // 0x140646a1f: sub rbx, rdx
    rbx = t274;

    // 0x140646a22: sub rbx, r14
    rbx = v7780;

    // 0x140646a25: sub rbx, rdi
    rbx = t275;

    // 0x140646a28: sub rbx, r9
    rbx = t276;

    // 0x140646a35: add rcx, rbx
    rcx = t277;

    // 0x140646a38: add rax, qword ptr [rbp - 0x118]
    rax = t278;

    // 0x140646a3f: add rax, qword ptr [rbp - 0x130]
    rax = t279;

    // 0x140646a46: add rax, rdi
    rax = t280;

    // 0x140646a49: add rax, r9
    rax = t281;

    // 0x140646a56: add rdx, rax
    rdx = t282;

    // 0x140646a59: imul rcx, r12
    rcx = t283;

    // 0x140646a5d: mov r14, r12
    r14 = v7747;

    // 0x140646a67: add rdx, rcx
    rdx = t284;

    // 0x140646a78: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3381;

    // 0x140646a96: mov r11, qword ptr [rbp - 0x110]
    r11 = v3198;

    // 0x140646aa8: mov r8, r11
    r8 = v7916;

    // 0x140646ad1: or rdx, r8
    rdx = v8003;

    // 0x140646ad4: mov r8, r11
    r8 = v7916;

    // 0x140646b04: add rdi, rcx
    rdi = v7910;

    // 0x140646b07: add rdi, rsi
    rdi = v8090;

    // 0x140646b0f: add rax, rdi
    rax = v8113;

    // 0x140646b20: mov r15, r12
    r15 = v7902;

    // 0x140646b23: sub rdx, rdi
    rdx = v8127;

    // 0x140646b26: sub rcx, rdi
    rcx = v7910;

    // 0x140646b29: mov r10, qword ptr [rbp - 0x40]
    r10 = v6385;

    // 0x140646b31: add rax, rdx
    rax = v8151;

    // 0x140646b34: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3041;

    // 0x140646b3b: add rdi, rcx
    rdi = v8163;

    // 0x140646b3e: sub rdi, rdx
    rdi = v8165;

    // 0x140646b41: mov rsi, rdi
    rsi = v8173;

    // 0x140646b44: mov r9, rdi
    r9 = v8173;

    // 0x140646b47: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6695;

    // 0x140646b4b: imul rsi, rbx
    rsi = v8181;

    // 0x140646b4f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2838;

    // 0x140646b56: add r8, rcx
    r8 = v8191;

    // 0x140646b59: sub r8, rdx
    r8 = v8193;

    // 0x140646b5c: sub r8, rsi
    r8 = t285;

    // 0x140646b5f: mov r12, qword ptr [rbp - 0x18]
    r12 = v6866;

    // 0x140646b67: lea rdi, [rsi + r8]
    rdi = v8187;

    // 0x140646b6b: add rax, rdi
    rax = v8223;

    // 0x140646b6e: sub r9, rdi
    r9 = t286;

    // 0x140646b71: mov edi, dword ptr [rbp - 0x38]
    rdi = t287;

    // 0x140646b74: add rdi, rcx
    rdi = v8242;

    // 0x140646b77: sub rdi, rdx
    rdi = v8244;

    // 0x140646b7a: sub rdi, rsi
    rdi = t288;

    // 0x140646b7d: sub rdi, r8
    rdi = v8260;

    // 0x140646b80: mov r8, qword ptr [rbp - 0x10]
    r8 = v7218;

    // 0x140646b84: imul r9, r8
    r9 = t289;

    // 0x140646b88: add rax, r9
    rax = t290;

    // 0x140646b8b: sub rdi, r9
    rdi = t291;

    // 0x140646b8e: or r14, qword ptr [rbp - 0x60]
    r14 = t292;

    // 0x140646b92: imul rdi, r14
    rdi = t293;

    // 0x140646b96: add rdi, rax
    rdi = t294;

    // 0x140646ba0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4302;

    // 0x140646ba4: or rcx, qword ptr [rbp - 0xb8]
    rcx = t295;

    // 0x140646bab: mov rax, qword ptr [rbp - 0xb0]
    rax = v4515;

    // 0x140646bb2: or rax, r10
    rax = t296;

    // 0x140646bb5: or rcx, rax
    rcx = t297;

    // 0x140646bbc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2851;

    // 0x140646bc3: mov r10, qword ptr [rbp - 0x100]
    r10 = v4674;

    // 0x140646bca: sub rsi, r10
    rsi = v8364;

    // 0x140646bcd: mov rax, rcx
    rax = v8346;

    // 0x140646bd0: imul rax, rsi
    rax = t298;

    // 0x140646bd4: lea rcx, [r10 + rax]
    rcx = v8378;

    // 0x140646bd8: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3106;

    // 0x140646bdf: sub rdi, rcx
    rdi = t299;

    // 0x140646be2: mov r9, rdi
    r9 = v8386;

    // 0x140646be5: imul r9, rbx
    r9 = v8394;

    // 0x140646be9: sub rsi, rax
    rsi = t300;

    // 0x140646bec: sub rsi, r9
    rsi = t301;

    // 0x140646bf3: sub rdi, r9
    rdi = t302;

    // 0x140646bf6: sub rdi, rsi
    rdi = v8420;

    // 0x140646bfc: sub rdx, rcx
    rdx = t303;

    // 0x140646bff: sub rdx, r9
    rdx = t304;

    // 0x140646c02: add r9, r10
    r9 = v8396;

    // 0x140646c05: add r9, rax
    r9 = t305;

    // 0x140646c08: imul rdi, r8
    rdi = t306;

    // 0x140646c0c: sub rdx, rdi
    rdx = t307;

    // 0x140646c0f: sub rdx, rsi
    rdx = v8474;

    // 0x140646c12: add r9, rsi
    r9 = v8462;

    // 0x140646c15: add r9, rdi
    r9 = t308;

    // 0x140646c18: imul rdx, r14
    rdx = t309;

    // 0x140646c1c: add r9, rdx
    r9 = t310;

    // 0x140646c30: mov r8, qword ptr [rbp - 0x148]
    r8 = v4653;

    // 0x140646c37: mov rsi, r8
    rsi = v8531;

    // 0x140646c3a: xor rsi, rdx
    rsi = v8529;

    // 0x140646c41: mov rcx, rsi
    rcx = v8542;

    // 0x140646c48: mov rax, rsi
    rax = v8542;

    // 0x140646c5f: mov rdi, r8
    rdi = v8531;

    // 0x140646c62: xor rdi, rsi
    rdi = v8578;

    // 0x140646c69: mov rcx, rdi
    rcx = v8589;

    // 0x140646c70: mov r9, rdi
    r9 = v8589;

    // 0x140646c85: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2879;

    // 0x140646c93: mov r10, r15
    r10 = v8131;

    // 0x140646ccc: mov rsi, r8
    rsi = v8531;

    // 0x140646ccf: xor rsi, rdx
    rsi = v8695;

    // 0x140646cd6: mov rcx, rsi
    rcx = v8706;

    // 0x140646cdd: mov rdi, rsi
    rdi = v8706;

    // 0x140646d18: mov rdi, r8
    rdi = v8531;

    // 0x140646d1b: xor rdi, rsi
    rdi = v8779;

    // 0x140646d22: mov rcx, rdi
    rcx = v8790;

    // 0x140646d25: mov r8, rdi
    r8 = v8790;

    // 0x140646d6b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2945;

    // 0x140646d72: sub r13, rcx
    r13 = t311;

    // 0x140646d75: imul r13, r14
    r13 = t312;

    // 0x140646d79: add r13, rcx
    r13 = t313;

    // 0x140646d8b: mov rax, qword ptr [rbp - 0x48]
    rax = v4967;

    // 0x140646d92: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3015;

    // 0x140646d99: sub rax, rcx
    rax = t314;

    // 0x140646d9c: imul rax, r14
    rax = t315;

    // 0x140646da0: mov rdi, r14
    rdi = v8298;

    // 0x140646da7: add rax, rcx
    rax = t316;

    // 0x140646dae: mov rax, qword ptr [rbp - 0x58]
    rax = v3028;

    // 0x140646db2: sub r11, rax
    r11 = v7916;

    // 0x140646db5: mov r9, qword ptr [rbp - 0x80]
    r9 = v4533;

    // 0x140646dcb: sub r14, r11
    r14 = v9010;

    // 0x140646dce: mov r10, qword ptr [rbp - 0x40]
    r10 = v6385;

    // 0x140646dd6: add r14, r11
    r14 = v9004;

    // 0x140646dd9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6695;

    // 0x140646ddd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7218;

    // 0x140646de1: or rcx, rdx
    rcx = t317;

    // 0x140646de4: or rcx, rdi
    rcx = t318;

    // 0x140646de7: or rcx, qword ptr [rbp - 0x18]
    rcx = v9047;

    // 0x140646df6: add r14, rsi
    r14 = v9061;

    // 0x140646df9: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3054;

    // 0x140646e00: mov rax, qword ptr [rbp - 0x28]
    rax = v4879;

    // 0x140646e04: sub rax, rcx
    rax = v9085;

    // 0x140646e07: imul rax, rdi
    rax = t319;

    // 0x140646e0b: add rax, rcx
    rax = v9095;

    // 0x140646e12: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3134;

    // 0x140646e16: shr sil, 5
    rsi = t6;

    // 0x140646e1a: mov rax, qword ptr [rbp - 0x68]
    rax = v3067;

    // 0x140646e1e: mov ecx, eax
    rcx = t320;

    // 0x140646e20: shr ecx, 5
    rcx = t321;

    // 0x140646e23: mov ebx, esi
    rbx = t322;

    // 0x140646e25: or bl, cl
    rbx = t323;

    // 0x140646e27: mov dil, byte ptr [rbp - 1]
    rdi = t324;

    // 0x140646e2f: adc sil, cl
    rsi = t325;

    // 0x140646e32: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4106;

    // 0x140646e3c: sbb sil, bl
    rsi = t326;

    // 0x140646e3f: shl sil, 5
    rsi = t327;

    // 0x140646e43: or sil, cl
    rsi = t328;

    // 0x140646e46: mov rcx, rsi
    rcx = v9193;

    // 0x140646e49: mov rsi, rax
    rsi = v9127;

    // 0x140646e4c: and rsi, 0xffffffffffffff00
    rsi = t329;

    // 0x140646e53: movzx r11d, cl
    r11 = t330;

    // 0x140646e57: or r11, rsi
    r11 = t331;

    // 0x140646e68: imul r8, r11
    r8 = t332;

    // 0x140646e6c: mov rdi, r9
    rdi = v9002;

    // 0x140646e6f: imul rdi, r11
    rdi = t333;

    // 0x140646e7d: imul r11, r9
    r11 = t334;

    // 0x140646e85: imul rcx, rdi
    rcx = t335;

    // 0x140646e89: imul rdi, rbx
    rdi = t336;

    // 0x140646e8d: add rdi, r11
    rdi = t337;

    // 0x140646e90: mov r9, qword ptr [rbp - 0x20]
    r9 = v6695;

    // 0x140646e94: mov r11, r9
    r11 = v9260;

    // 0x140646e97: or r11, r10
    r11 = t338;

    // 0x140646e9a: or r11, rdx
    r11 = t339;

    // 0x140646e9d: mov r10, rdx
    r10 = v9038;

    // 0x140646ea0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6866;

    // 0x140646ea4: or r11, rbx
    r11 = v9271;

    // 0x140646ea7: add rax, rdi
    rax = t340;

    // 0x140646eaa: imul rax, r11
    rax = t341;

    // 0x140646eae: or r12, qword ptr [rbp - 0x90]
    r12 = v8755;

    // 0x140646eb7: or r12, qword ptr [rbp - 0xb0]
    r12 = v8671;

    // 0x140646ec1: add rdx, rsi
    rdx = v9204;

    // 0x140646ec4: add rdx, rdi
    rdx = t342;

    // 0x140646ec7: add rcx, r8
    rcx = t343;

    // 0x140646eca: sub rdx, rax
    rdx = t344;

    // 0x140646ecd: add rcx, rax
    rcx = t345;

    // 0x140646ed0: imul rdx, qword ptr [rbp - 0x38]
    rdx = t346;

    // 0x140646ed5: add rcx, rdx
    rcx = t347;

    // 0x140646edc: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3093;

    // 0x140646ee3: mov rax, qword ptr [rbp - 0x108]
    rax = v5261;

    // 0x140646eea: sub rcx, rax
    rcx = v9387;

    // 0x140646eed: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8346;

    // 0x140646ef1: imul rdx, rcx
    rdx = t348;

    // 0x140646ef9: lea rsi, [rax + rdx]
    rsi = v9401;

    // 0x140646f01: mov rax, qword ptr [rbp - 0x58]
    rax = v3028;

    // 0x140646f05: sub rax, rsi
    rax = t349;

    // 0x140646f08: mov r8, rax
    r8 = v9431;

    // 0x140646f0b: mov rsi, rax
    rsi = v9431;

    // 0x140646f0e: imul r8, r9
    r8 = v9439;

    // 0x140646f12: sub rcx, rdx
    rcx = t350;

    // 0x140646f15: sub rcx, r8
    rcx = t351;

    // 0x140646f23: sub rsi, r8
    rsi = t352;

    // 0x140646f26: sub rsi, rcx
    rsi = v9478;

    // 0x140646f29: mov rdi, rsi
    rdi = v9486;

    // 0x140646f2f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3381;

    // 0x140646f39: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4674;

    // 0x140646f45: imul rdi, r10
    rdi = t353;

    // 0x140646f64: mov r11, rsi
    r11 = v9504;

    // 0x140646ff1: mov rsi, r11
    rsi = v9560;

    // 0x140646ff7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3381;

    // 0x14064700d: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x140647014: mov rax, qword ptr [rbp - 0x30]
    rax = v7881;

    // 0x14064701c: mov rax, qword ptr [rbp - 0xc8]
    rax = v8309;

    // 0x140647028: mov rax, qword ptr [rbp - 0xd8]
    rax = v8510;

    // 0x140647034: mov rax, qword ptr [rbp - 0xe0]
    rax = v8901;

    // 0x140647043: mov rax, qword ptr [rbp - 0x48]
    rax = v8973;

    // 0x140647057: mov rax, qword ptr [rbp - 0x28]
    rax = v9099;

    // 0x140647063: seta al
    rax = t354;

    // 0x140647066: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9368;

    // 0x14064707f: sete dl
    rdx = t355;

    // 0x140647082: and dl, dil
    rdx = t356;

    // 0x140647085: or dl, al
    rdx = t356;

    // 0x140647087: add dl, sil
    rdx = t356;

    // 0x140647098: mov rax, qword ptr [rbp - 0x70]
    rax = v9416;

    // 0x14064709c: add rax, r8
    rax = t357;

    // 0x14064709f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9516;

    // 0x1406470a3: add rax, rdx
    rax = t358;

    // 0x1406470a6: sub rcx, rax
    rcx = t359;

    // 0x1406470a9: mov rax, qword ptr [rbp - 0xf8]
    rax = v9463;

    // 0x1406470b0: sub rcx, rax
    rcx = v10042;

    // 0x1406470b3: imul rcx, qword ptr [rbp - 0x38]
    rcx = t360;

    // 0x1406470b8: add r8, qword ptr [rbp - 0x108]
    r8 = v9443;

    // 0x1406470bf: add r8, qword ptr [rbp - 0x50]
    r8 = t361;

    // 0x1406470c3: add r8, rax
    r8 = v10072;

    // 0x1406470c6: add r8, rdx
    r8 = t362;

    // 0x1406470c9: add r8, rcx
    r8 = t363;

    // 0x1406470de: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2825;

    // 0x1406470e8: add rax, qword ptr [rbp - 0xa0]
    rax = t364;

    // 0x1406470f9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2879;

    // 0x14064710d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6385;

    // 0x140647111: imul rax, rdi
    rax = t365;

    // 0x140647115: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2989;

    // 0x14064711c: sub rdx, rax
    rdx = t366;

    // 0x14064711f: add rcx, rdx
    rcx = t367;

    // 0x140647122: mov rdx, rcx
    rdx = v10172;

    // 0x140647125: mov r9, qword ptr [rbp - 0x20]
    r9 = v6695;

    // 0x140647129: imul rdx, r9
    rdx = v10180;

    // 0x14064712d: add rax, rdx
    rax = t368;

    // 0x140647130: sub rcx, rdx
    rcx = t369;

    // 0x14064713d: sub rdx, rax
    rdx = t370;

    // 0x140647140: mov r13, qword ptr [rbp - 0x18]
    r13 = v6866;

    // 0x140647148: sub rcx, rdx
    rcx = v10196;

    // 0x14064714b: add rdx, rax
    rdx = v10188;

    // 0x140647158: add rax, rdx
    rax = t371;

    // 0x14064715b: mov r14, qword ptr [rbp - 0x10]
    r14 = v7218;

    // 0x14064715f: imul rcx, r14
    rcx = t372;

    // 0x140647163: add rax, rcx
    rax = t373;

    // 0x140647185: mov r11, qword ptr [rbp - 0x120]
    r11 = v3002;

    // 0x14064719c: mov r15, qword ptr [rbp - 0x80]
    r15 = v4533;

    // 0x1406471a0: imul rdx, r15
    rdx = t374;

    // 0x1406471ae: add rcx, rdx
    rcx = t375;

    // 0x1406471b1: imul rcx, rdi
    rcx = t376;

    // 0x1406471c2: imul r8, r9
    r8 = v10324;

    // 0x1406471c6: sub rdx, rcx
    rdx = t377;

    // 0x1406471d3: lea rdi, [rdx + rsi]
    rdi = t378;

    // 0x1406471d7: imul rdi, r9
    rdi = v10346;

    // 0x1406471db: imul r9, rax
    r9 = v10292;

    // 0x1406471f3: sub rax, r10
    rax = v10370;

    // 0x1406471f6: add r10, r9
    r10 = v10352;

    // 0x14064720a: add r9, rax
    r9 = v10396;

    // 0x140647215: mov r9, qword ptr [rbp - 0x140]
    r9 = v7289;

    // 0x14064721c: add r9, r11
    r9 = t379;

    // 0x14064721f: sub r9, r8
    r9 = t380;

    // 0x140647222: mov r10, rbx
    r10 = v10117;

    // 0x14064723a: sub r9, r8
    r9 = v10437;

    // 0x14064723d: mov rbx, r9
    rbx = v10463;

    // 0x14064724a: add r9, rbx
    r9 = t381;

    // 0x14064724d: add r8, rax
    r8 = v10447;

    // 0x14064725d: imul r9, r14
    r9 = t382;

    // 0x140647261: add rax, r9
    rax = t383;

    // 0x140647292: imul rax, r15
    rax = t384;

    // 0x140647296: sub rdx, rdi
    rdx = t385;

    // 0x1406472a3: add r8, rdx
    r8 = t386;

    // 0x1406472aa: sub rdx, r8
    rdx = v10559;

    // 0x1406472ad: add rsi, rdx
    rsi = t387;

    // 0x1406472b0: imul rsi, r14
    rsi = t388;

    // 0x1406472b4: sub rdx, rsi
    rdx = t389;

    // 0x1406472c1: add r9, rdx
    r9 = t390;

    // 0x1406472c4: imul r9, qword ptr [rbp - 0x60]
    r9 = v10611;

    // 0x1406472c9: sub rdx, r9
    rdx = t391;

    // 0x1406472d6: add r10, rdx
    r10 = t392;

    // 0x1406472d9: imul r10, qword ptr [rbp - 0x98]
    r10 = t393;

    // 0x1406472e1: add rax, r11
    rax = t394;

    // 0x1406472e4: add rax, rcx
    rax = t395;

    // 0x1406472e7: add rax, rdi
    rax = t396;

    // 0x1406472ea: add rax, r8
    rax = v10661;

    // 0x1406472ed: add rax, rsi
    rax = t397;

    // 0x1406472f0: add rax, r9
    rax = t398;

    // 0x1406472f3: add rax, r10
    rax = t399;

    // 0x140647300: add rcx, rax
    rcx = t400;

    // 0x140647303: add rcx, qword ptr [rbp - 0x30]
    rcx = t401;

    // 0x14064730e: pop rbp
    rbp = v2057;

    // 0x140488ba3: mov rsp, r12
    rsp = v9848;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9863;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9876;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9889;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9902;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9075;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9926;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9941;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10096;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400f59ba: lea rbp, [rsp + 0x80]
    rbp = 0x7fff001feda0;

    // 0x1400f59c2: mov r15, r9
    r15 = v10775;

    // 0x1400f59da: mov r9, qword ptr [rbp + 0x280]
    r9 = v5607;

    // 0x1400f59eb: mov r8, r9
    r8 = v10957;

    // 0x1400f59f2: mov rax, r8
    rax = v10963;

    // 0x1400f59f9: mov rcx, r8
    rcx = v10963;

    // 0x1400f5e58: imul r13, rax
    r13 = 0x57aed1ab8bcfa7c0;

    // 0x1400f5e94: imul rbx, rax
    rbx = 0xeb86cd034b0f2300;

    // 0x1400f5ea9: imul r14, rax
    r14 = 0xe9be87e0d4c54e00;

    // 0x1400f5ec6: imul r12, rax
    r12 = 0x582d1bdce9a66900;

    // 0x1400f5f1a: xor rsi, r11
    rsi = 0xf7a8b3e2b6377b37;

    // 0x1400f5f27: imul r10, rax
    r10 = 0xef5cb1472a7a6a80;

    // 0x1400f5f42: xor r11, r8
    r11 = 0xb44fd2a524d53fa9;

    // 0x1400f5f4c: xor r9d, 0x4773486e
    r9 = 0xde9205ae;

    // 0x1400f5f98: xor r8, r14
    r8 = 0x2ab122f6753804e0;

    // 0x1400f5fbb: mov rdi, qword ptr [rbp + 0x298]
    rdi = v5726;

    // 0x1400f5fc2: shl r15, 0xe
    r15 = t402;

    // 0x1400f5fc6: or r15, qword ptr [rbp + 0x290]
    r15 = v12210;

    // 0x1400f5fd0: or rdi, qword ptr [rbp + 0x2a0]
    rdi = v12224;

    // 0x1400f6028: mov rax, qword ptr [rbp + 0x1d0]
    rax = v10801;

    // 0x1400f603d: mov rcx, qword ptr [rbp + 0x1b0]
    rcx = v11422;

    // 0x1400f6044: xor rcx, qword ptr [rbp + 0x280]
    rcx = 0xa1493984e957dff9;

    // 0x1400f604b: mov rdx, qword ptr [rbp + 0x120]
    rdx = v11448;

    // 0x1400f6052: mov rax, qword ptr [rbp + 0x190]
    rax = v11369;

    // 0x1400f6059: call rax
    rsp = 0x7fff001fed18;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t403;
    *(uint8_t*)0x7fff001fee4e = t404;
    *(uint8_t*)0x7fff001fee4d = t405;
    *(uint8_t*)0x7fff001fee4c = t406;
    *(uint8_t*)0x7fff001fee4b = t407;
    *(uint8_t*)0x7fff001fee4a = t408;
    *(uint8_t*)0x7fff001fee49 = t409;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t410;
    *(uint8_t*)0x7fff001fee76 = t411;
    *(uint8_t*)0x7fff001fee75 = t412;
    *(uint8_t*)0x7fff001fee74 = t413;
    *(uint8_t*)0x7fff001fee73 = t414;
    *(uint8_t*)0x7fff001fee72 = t415;
    *(uint8_t*)0x7fff001fee71 = t416;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t424;
    *(uint8_t*)0x7fff001feece = t425;
    *(uint8_t*)0x7fff001feecd = t426;
    *(uint8_t*)0x7fff001feecc = t427;
    *(uint8_t*)0x7fff001feecb = t428;
    *(uint8_t*)0x7fff001feeca = t429;
    *(uint8_t*)0x7fff001feec9 = t430;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t431;
    *(uint8_t*)0x7fff001fee26 = t432;
    *(uint8_t*)0x7fff001fee25 = t433;
    *(uint8_t*)0x7fff001fee24 = t434;
    *(uint8_t*)0x7fff001fee23 = t435;
    *(uint8_t*)0x7fff001fee22 = t436;
    *(uint8_t*)0x7fff001fee21 = t437;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t438;
    *(uint8_t*)0x7fff001fef2e = t439;
    *(uint8_t*)0x7fff001fef2d = t440;
    *(uint8_t*)0x7fff001fef2c = t441;
    *(uint8_t*)0x7fff001fef2b = t442;
    *(uint8_t*)0x7fff001fef2a = t443;
    *(uint8_t*)0x7fff001fef29 = t444;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t445;
    *(uint8_t*)0x7fff001fef3e = t446;
    *(uint8_t*)0x7fff001fef3d = t447;
    *(uint8_t*)0x7fff001fef3c = t448;
    *(uint8_t*)0x7fff001fef3b = t449;
    *(uint8_t*)0x7fff001fef3a = t450;
    *(uint8_t*)0x7fff001fef39 = t451;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t452;
    *(uint8_t*)0x7fff001fef46 = t453;
    *(uint8_t*)0x7fff001fef45 = t454;
    *(uint8_t*)0x7fff001fef44 = t455;
    *(uint8_t*)0x7fff001fef43 = t456;
    *(uint8_t*)0x7fff001fef42 = t457;
    *(uint8_t*)0x7fff001fef41 = t458;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t459;
    *(uint8_t*)0x7fff001fef66 = t460;
    *(uint8_t*)0x7fff001fef65 = t461;
    *(uint8_t*)0x7fff001fef64 = t462;
    *(uint8_t*)0x7fff001fef63 = t463;
    *(uint8_t*)0x7fff001fef62 = t464;
    *(uint8_t*)0x7fff001fef61 = t465;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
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
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t466;
    *(uint8_t*)0x7fff001fef96 = t467;
    *(uint8_t*)0x7fff001fef95 = t468;
    *(uint8_t*)0x7fff001fef94 = t469;
    *(uint8_t*)0x7fff001fef93 = t470;
    *(uint8_t*)0x7fff001fef92 = t471;
    *(uint8_t*)0x7fff001fef91 = t472;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t473;
    *(uint8_t*)0x7fff001fef9e = t474;
    *(uint8_t*)0x7fff001fef9d = t475;
    *(uint8_t*)0x7fff001fef9c = t476;
    *(uint8_t*)0x7fff001fef9b = t477;
    *(uint8_t*)0x7fff001fef9a = t478;
    *(uint8_t*)0x7fff001fef99 = t479;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t480;
    *(uint8_t*)0x7fff001fefb6 = t481;
    *(uint8_t*)0x7fff001fefb5 = t482;
    *(uint8_t*)0x7fff001fefb4 = t483;
    *(uint8_t*)0x7fff001fefb3 = t484;
    *(uint8_t*)0x7fff001fefb2 = t485;
    *(uint8_t*)0x7fff001fefb1 = t486;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404642eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141724a95: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141724a99: mov dword ptr [r12 + 0x198], 0xb7926206
    *(uint32_t*)0x7fff001fefd8 = 0xb7926206;

    // 0x141724aaf: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x141724ac1: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x141724ad6: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x1406459b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t459;
    *(uint8_t*)0x7fff001fee36 = t460;
    *(uint8_t*)0x7fff001fee35 = t461;
    *(uint8_t*)0x7fff001fee34 = t462;
    *(uint8_t*)0x7fff001fee33 = t463;
    *(uint8_t*)0x7fff001fee32 = t464;
    *(uint8_t*)0x7fff001fee31 = t465;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406459c6: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v2825;

    // 0x1406459d2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t487;
    *(uint8_t*)0x7fff001fed6e = t488;
    *(uint8_t*)0x7fff001fed6d = t489;
    *(uint8_t*)0x7fff001fed6c = t490;
    *(uint8_t*)0x7fff001fed6b = t491;
    *(uint8_t*)0x7fff001fed6a = t492;
    *(uint8_t*)0x7fff001fed69 = t493;
    *(uint64_t*)0x7fff001fed68 = v2838;

    // 0x1406459de: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t494;
    *(uint8_t*)0x7fff001fed5e = t495;
    *(uint8_t*)0x7fff001fed5d = t496;
    *(uint8_t*)0x7fff001fed5c = t497;
    *(uint8_t*)0x7fff001fed5b = t498;
    *(uint8_t*)0x7fff001fed5a = t499;
    *(uint8_t*)0x7fff001fed59 = t500;
    *(uint64_t*)0x7fff001fed58 = v2851;

    // 0x1406459ea: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t501;
    *(uint8_t*)0x7fff001fedfe = t502;
    *(uint8_t*)0x7fff001fedfd = t503;
    *(uint8_t*)0x7fff001fedfc = t504;
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint64_t*)0x7fff001fedf8 = v2864;

    // 0x140645a17: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa0c655d9e4e9d9b0;

    // 0x140645a4b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t508;
    *(uint8_t*)0x7fff001fed56 = t509;
    *(uint8_t*)0x7fff001fed55 = t510;
    *(uint8_t*)0x7fff001fed54 = t511;
    *(uint8_t*)0x7fff001fed53 = t512;
    *(uint8_t*)0x7fff001fed52 = t513;
    *(uint8_t*)0x7fff001fed51 = t514;
    *(uint64_t*)0x7fff001fed50 = v2945;

    // 0x140645a56: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x140645a68: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2989;

    // 0x140645a77: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3002;

    // 0x140645a86: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t515;
    *(uint8_t*)0x7fff001fecd6 = t516;
    *(uint8_t*)0x7fff001fecd5 = t517;
    *(uint8_t*)0x7fff001fecd4 = t518;
    *(uint8_t*)0x7fff001fecd3 = t519;
    *(uint8_t*)0x7fff001fecd2 = t520;
    *(uint8_t*)0x7fff001fecd1 = t521;
    *(uint64_t*)0x7fff001fecd0 = v3015;

    // 0x140645a95: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3028;

    // 0x140645aa1: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t522;
    *(uint8_t*)0x7fff001fed76 = t523;
    *(uint8_t*)0x7fff001fed75 = t524;
    *(uint8_t*)0x7fff001fed74 = t525;
    *(uint8_t*)0x7fff001fed73 = t526;
    *(uint8_t*)0x7fff001fed72 = t527;
    *(uint8_t*)0x7fff001fed71 = t528;
    *(uint64_t*)0x7fff001fed70 = v3041;

    // 0x140645ab0: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3054;

    // 0x140645abf: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t529;
    *(uint8_t*)0x7fff001fedce = t530;
    *(uint8_t*)0x7fff001fedcd = t531;
    *(uint8_t*)0x7fff001fedcc = t532;
    *(uint8_t*)0x7fff001fedcb = t533;
    *(uint8_t*)0x7fff001fedca = t534;
    *(uint8_t*)0x7fff001fedc9 = t535;
    *(uint64_t*)0x7fff001fedc8 = v3067;

    // 0x140645acb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t536;
    *(uint8_t*)0x7fff001fee16 = t537;
    *(uint8_t*)0x7fff001fee15 = t538;
    *(uint8_t*)0x7fff001fee14 = t539;
    *(uint8_t*)0x7fff001fee13 = t540;
    *(uint8_t*)0x7fff001fee12 = t541;
    *(uint8_t*)0x7fff001fee11 = t542;
    *(uint64_t*)0x7fff001fee10 = v3080;

    // 0x140645ad7: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t543;
    *(uint8_t*)0x7fff001fed3e = t544;
    *(uint8_t*)0x7fff001fed3d = t545;
    *(uint8_t*)0x7fff001fed3c = t546;
    *(uint8_t*)0x7fff001fed3b = t547;
    *(uint8_t*)0x7fff001fed3a = t548;
    *(uint8_t*)0x7fff001fed39 = t549;
    *(uint64_t*)0x7fff001fed38 = v3093;

    // 0x140645ae6: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xb7;
    *(uint8_t*)0x7fff001fed62 = 0x92;
    *(uint8_t*)0x7fff001fed61 = 0x62;
    *(uint64_t*)0x7fff001fed60 = v3106;

    // 0x140645af5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3119;

    // 0x140645b06: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t550;
    *(uint8_t*)0x7fff001fedc6 = t551;
    *(uint8_t*)0x7fff001fedc5 = t552;
    *(uint8_t*)0x7fff001fedc4 = t553;
    *(uint8_t*)0x7fff001fedc3 = t554;
    *(uint8_t*)0x7fff001fedc2 = t555;
    *(uint8_t*)0x7fff001fedc1 = t556;
    *(uint64_t*)0x7fff001fedc0 = v3134;

    // 0x140645b42: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3198;

    // 0x140645b77: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd79253bc7f00788;

    // 0x140645bbb: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t557;
    *(uint8_t*)0x7fff001fee0e = t558;
    *(uint8_t*)0x7fff001fee0d = t559;
    *(uint8_t*)0x7fff001fee0c = t560;
    *(uint8_t*)0x7fff001fee0b = t561;
    *(uint8_t*)0x7fff001fee0a = t562;
    *(uint8_t*)0x7fff001fee09 = t563;
    *(uint64_t*)0x7fff001fee08 = v2877;

    // 0x140645bd2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t564;
    *(uint8_t*)0x7fff001fedee = t565;
    *(uint8_t*)0x7fff001feded = t566;
    *(uint8_t*)0x7fff001fedec = t567;
    *(uint8_t*)0x7fff001fedeb = t568;
    *(uint8_t*)0x7fff001fedea = t569;
    *(uint8_t*)0x7fff001fede9 = t570;
    *(uint64_t*)0x7fff001fede8 = v3341;

    // 0x140645c5b: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3381;

    // 0x140645cd4: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3259;

    // 0x140645ce2: setne byte ptr [rax + rcx]
    *(uint8_t*)0x143 = 0x0;

    // 0x140645e1b: mov edx, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x140645e25: lea r10d, [r9 + r11]
    *(bytes<0>*)<sym> = t572;

    // 0x140645e33: mov edx, r11d
    *(bytes<0>*)<sym> = t573;

    // 0x140645e39: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t574;
    *(uint8_t*)0x7fff001fee2e = t574;

    // 0x140645e3f: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t575;
    *(uint8_t*)0x7fff001fee2f = t575;

    // 0x140645e48: lea edx, [rcx + r10]
    *(bytes<0>*)<sym> = t576;

    // 0x140645e5a: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t577;
    *(uint8_t*)0x7fff001fece6 = t578;
    *(uint8_t*)0x7fff001fece5 = t579;
    *(uint8_t*)0x7fff001fece4 = t580;
    *(uint8_t*)0x7fff001fece3 = t581;
    *(uint8_t*)0x7fff001fece2 = t582;
    *(uint8_t*)0x7fff001fece1 = t583;
    *(uint64_t*)0x7fff001fece0 = v4106;

    // 0x140645e61: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140645e6a: cmp bl, dl
    *(bytes<0>*)<sym> = t584;

    // 0x140645e74: movzx ecx, cl
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x140645ee7: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4302;

    // 0x140645ef5: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t587;
    *(uint8_t*)0x7fff001fedd6 = t588;
    *(uint8_t*)0x7fff001fedd5 = t589;
    *(uint8_t*)0x7fff001fedd4 = t590;
    *(uint8_t*)0x7fff001fedd3 = t591;
    *(uint8_t*)0x7fff001fedd2 = t592;
    *(uint8_t*)0x7fff001fedd1 = t593;
    *(uint64_t*)0x7fff001fedd0 = v4179;

    // 0x140645f1e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t594;
    *(uint8_t*)0x7fff001fedf6 = t595;
    *(uint8_t*)0x7fff001fedf5 = t596;
    *(uint8_t*)0x7fff001fedf4 = t597;
    *(uint8_t*)0x7fff001fedf3 = t598;
    *(uint8_t*)0x7fff001fedf2 = t599;
    *(uint8_t*)0x7fff001fedf1 = t600;
    *(uint64_t*)0x7fff001fedf0 = v4275;

    // 0x140645f34: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4411;

    // 0x140645f7e: cmp r10, rcx
    *(bytes<0>*)<sym> = t601;

    // 0x140645f85: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4515;

    // 0x140645f94: and ecx, edx
    *(bytes<0>*)<sym> = t602;

    // 0x140645f9d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t603;
    *(uint8_t*)0x7fff001fedb6 = t604;
    *(uint8_t*)0x7fff001fedb5 = t605;
    *(uint8_t*)0x7fff001fedb4 = t606;
    *(uint8_t*)0x7fff001fedb3 = t607;
    *(uint8_t*)0x7fff001fedb2 = t608;
    *(uint8_t*)0x7fff001fedb1 = t609;
    *(uint64_t*)0x7fff001fedb0 = v4533;

    // 0x140645fbb: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4563;

    // 0x140645ffe: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4653;

    // 0x140646010: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4674;

    // 0x14064607d: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1406460d6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t610;
    *(uint8_t*)0x7fff001fee0e = t611;
    *(uint8_t*)0x7fff001fee0d = t612;
    *(uint8_t*)0x7fff001fee0c = t613;
    *(uint8_t*)0x7fff001fee0b = t614;
    *(uint8_t*)0x7fff001fee0a = t615;
    *(uint8_t*)0x7fff001fee09 = t616;
    *(uint64_t*)0x7fff001fee08 = v4879;

    // 0x1406460e4: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0xdb;
    *(uint8_t*)0x7fff001fedbe = 0xf9;
    *(uint8_t*)0x7fff001fedbd = 0x2b;
    *(uint8_t*)0x7fff001fedbc = 0x95;
    *(uint8_t*)0x7fff001fedbb = 0x34;
    *(uint8_t*)0x7fff001fedba = 0x25;
    *(uint8_t*)0x7fff001fedb9 = 0x1f;
    *(uint64_t*)0x7fff001fedb8 = v2879;

    // 0x140646130: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4981;

    // 0x14064615c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4967;

    // 0x140646165: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14064616c: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xffffc001;

    // 0x14064618e: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14064619f: mov qword ptr [r9 + r12], rax
    *(uint8_t*)0x7fff001ff057 = t617;
    *(uint8_t*)0x7fff001ff056 = t618;
    *(uint8_t*)0x7fff001ff055 = t619;
    *(uint8_t*)0x7fff001ff054 = t620;
    *(uint8_t*)0x7fff001ff053 = t621;
    *(uint8_t*)0x7fff001ff052 = t622;
    *(uint8_t*)0x7fff001ff051 = t623;
    *(uint64_t*)0x7fff001ff050 = v5154;

    // 0x140646229: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140646231: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14064623b: mov qword ptr [r15 + r12], rbx
    *(uint8_t*)0x7fff001ff04f = t624;
    *(uint8_t*)0x7fff001ff04e = t625;
    *(uint8_t*)0x7fff001ff04d = t626;
    *(uint8_t*)0x7fff001ff04c = t627;
    *(uint8_t*)0x7fff001ff04b = t628;
    *(uint8_t*)0x7fff001ff04a = t629;
    *(uint8_t*)0x7fff001ff049 = t630;
    *(uint64_t*)0x7fff001ff048 = v5375;

    // 0x140646262: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5261;

    // 0x14064626d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140646279: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140646286: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140646290: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406462af: mov qword ptr [rax + rdi], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v5221;

    // 0x1406462cd: mov qword ptr [r9 + rdi], r13
    *(uint8_t*)0x7fff001ff027 = 0xb1;
    *(uint8_t*)0x7fff001ff026 = 0x33;
    *(uint8_t*)0x7fff001ff025 = 0x57;
    *(uint8_t*)0x7fff001ff024 = 0xdd;
    *(uint8_t*)0x7fff001ff023 = 0xf9;
    *(uint8_t*)0x7fff001ff022 = 0xe3;
    *(uint8_t*)0x7fff001ff021 = 0xbe;
    *(uint64_t*)0x7fff001ff020 = v5607;

    // 0x140646310: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v5663;

    // 0x14064634f: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x8;
    *(uint64_t*)0x7fff001ff038 = v5726;

    // 0x140646381: mov dword ptr [rcx + rdi], eax
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x1;
    *(uint32_t*)0x7fff001ff028 = 0x1;

    // 0x1406463eb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t631;
    *(uint8_t*)0x7fff001fed9e = t632;
    *(uint8_t*)0x7fff001fed9d = t633;
    *(uint8_t*)0x7fff001fed9c = t634;
    *(uint8_t*)0x7fff001fed9b = t635;
    *(uint8_t*)0x7fff001fed9a = t636;
    *(uint8_t*)0x7fff001fed99 = t637;
    *(uint64_t*)0x7fff001fed98 = v5902;

    // 0x140646476: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v6043;

    // 0x140646541: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t638;
    *(uint8_t*)0x7fff001fecfe = t639;
    *(uint8_t*)0x7fff001fecfd = t640;
    *(uint8_t*)0x7fff001fecfc = t641;
    *(uint8_t*)0x7fff001fecfb = t642;
    *(uint8_t*)0x7fff001fecfa = t643;
    *(uint8_t*)0x7fff001fecf9 = t644;
    *(uint64_t*)0x7fff001fecf8 = v6277;

    // 0x14064658e: cmp r9, rcx
    *(bytes<0>*)<sym> = t645;

    // 0x140646599: and ecx, esi
    *(bytes<0>*)<sym> = t646;

    // 0x14064659e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t647;
    *(uint8_t*)0x7fff001fedf6 = t648;
    *(uint8_t*)0x7fff001fedf5 = t649;
    *(uint8_t*)0x7fff001fedf4 = t650;
    *(uint8_t*)0x7fff001fedf3 = t651;
    *(uint8_t*)0x7fff001fedf2 = t652;
    *(uint8_t*)0x7fff001fedf1 = t653;
    *(uint64_t*)0x7fff001fedf0 = v6385;

    // 0x1406465d1: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t654;
    *(uint8_t*)0x7fff001fed96 = t655;
    *(uint8_t*)0x7fff001fed95 = t656;
    *(uint8_t*)0x7fff001fed94 = t657;
    *(uint8_t*)0x7fff001fed93 = t658;
    *(uint8_t*)0x7fff001fed92 = t659;
    *(uint8_t*)0x7fff001fed91 = t660;
    *(uint64_t*)0x7fff001fed90 = v6456;

    // 0x1406466a0: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6695;

    // 0x1406466fd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x55a3381fd0aa177a;

    // 0x140646736: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6866;

    // 0x140646744: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x28;
    *(uint8_t*)0x7fff001fed8e = 0x79;
    *(uint8_t*)0x7fff001fed8d = 0x93;
    *(uint8_t*)0x7fff001fed8c = 0x9c;
    *(uint8_t*)0x7fff001fed8b = 0xcf;
    *(uint8_t*)0x7fff001fed8a = 0x4b;
    *(uint8_t*)0x7fff001fed89 = 0x84;
    *(uint64_t*)0x7fff001fed88 = v6897;

    // 0x140646853: and ecx, r12d
    *(bytes<0>*)<sym> = t661;

    // 0x140646859: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t662;
    *(uint8_t*)0x7fff001fee26 = t663;
    *(uint8_t*)0x7fff001fee25 = t664;
    *(uint8_t*)0x7fff001fee24 = t665;
    *(uint8_t*)0x7fff001fee23 = t666;
    *(uint8_t*)0x7fff001fee22 = t667;
    *(uint8_t*)0x7fff001fee21 = t668;
    *(uint64_t*)0x7fff001fee20 = v7218;

    // 0x14064688c: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t669;
    *(uint8_t*)0x7fff001fecf6 = t670;
    *(uint8_t*)0x7fff001fecf5 = t671;
    *(uint8_t*)0x7fff001fecf4 = t672;
    *(uint8_t*)0x7fff001fecf3 = t673;
    *(uint8_t*)0x7fff001fecf2 = t674;
    *(uint8_t*)0x7fff001fecf1 = t675;
    *(uint64_t*)0x7fff001fecf0 = v7289;

    // 0x1406468b4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t676;
    *(uint8_t*)0x7fff001fed06 = t677;
    *(uint8_t*)0x7fff001fed05 = t678;
    *(uint8_t*)0x7fff001fed04 = t679;
    *(uint8_t*)0x7fff001fed03 = t680;
    *(uint8_t*)0x7fff001fed02 = t681;
    *(uint8_t*)0x7fff001fed01 = t682;
    *(uint64_t*)0x7fff001fed00 = v7347;

    // 0x1406469bb: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7654;

    // 0x140646a0a: mov qword ptr [r13 + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xf;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v7731;

    // 0x140646a0f: and r12d, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x140646a60: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t684;
    *(uint8_t*)0x7fff001fed9e = t685;
    *(uint8_t*)0x7fff001fed9d = t686;
    *(uint8_t*)0x7fff001fed9c = t687;
    *(uint8_t*)0x7fff001fed9b = t688;
    *(uint8_t*)0x7fff001fed9a = t689;
    *(uint8_t*)0x7fff001fed99 = t690;
    *(uint64_t*)0x7fff001fed98 = v7747;

    // 0x140646a6a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t691;
    *(uint8_t*)0x7fff001fee06 = t692;
    *(uint8_t*)0x7fff001fee05 = t693;
    *(uint8_t*)0x7fff001fee04 = t694;
    *(uint8_t*)0x7fff001fee03 = t695;
    *(uint8_t*)0x7fff001fee02 = t696;
    *(uint8_t*)0x7fff001fee01 = t697;
    *(uint64_t*)0x7fff001fee00 = v7881;

    // 0x140646abe: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140646add: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140646ae5: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140646b71: mov edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t698;

    // 0x140646b99: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t699;
    *(uint8_t*)0x7fff001fed6e = t700;
    *(uint8_t*)0x7fff001fed6d = t701;
    *(uint8_t*)0x7fff001fed6c = t702;
    *(uint8_t*)0x7fff001fed6b = t703;
    *(uint8_t*)0x7fff001fed6a = t704;
    *(uint8_t*)0x7fff001fed69 = t705;
    *(uint64_t*)0x7fff001fed68 = v8309;

    // 0x140646bb8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t706;
    *(uint8_t*)0x7fff001fede6 = t707;
    *(uint8_t*)0x7fff001fede5 = t708;
    *(uint8_t*)0x7fff001fede4 = t709;
    *(uint8_t*)0x7fff001fede3 = t710;
    *(uint8_t*)0x7fff001fede2 = t711;
    *(uint8_t*)0x7fff001fede1 = t712;
    *(uint64_t*)0x7fff001fede0 = v8346;

    // 0x140646c1f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t713;
    *(uint8_t*)0x7fff001fed5e = t714;
    *(uint8_t*)0x7fff001fed5d = t715;
    *(uint8_t*)0x7fff001fed5c = t716;
    *(uint8_t*)0x7fff001fed5b = t717;
    *(uint8_t*)0x7fff001fed5a = t718;
    *(uint8_t*)0x7fff001fed59 = t719;
    *(uint64_t*)0x7fff001fed58 = v8510;

    // 0x140646cb0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8671;

    // 0x140646cfe: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8755;

    // 0x140646d57: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x140646d7c: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t720;
    *(uint8_t*)0x7fff001fed56 = t721;
    *(uint8_t*)0x7fff001fed55 = t722;
    *(uint8_t*)0x7fff001fed54 = t723;
    *(uint8_t*)0x7fff001fed53 = t724;
    *(uint8_t*)0x7fff001fed52 = t725;
    *(uint8_t*)0x7fff001fed51 = t726;
    *(uint64_t*)0x7fff001fed50 = v8901;

    // 0x140646da3: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t727;
    *(uint8_t*)0x7fff001fedfe = t728;
    *(uint8_t*)0x7fff001fedfd = t729;
    *(uint8_t*)0x7fff001fedfc = t730;
    *(uint8_t*)0x7fff001fedfb = t731;
    *(uint8_t*)0x7fff001fedfa = t732;
    *(uint8_t*)0x7fff001fedf9 = t733;
    *(uint64_t*)0x7fff001fedf8 = v8298;

    // 0x140646daa: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t734;
    *(uint8_t*)0x7fff001fedee = t735;
    *(uint8_t*)0x7fff001feded = t736;
    *(uint8_t*)0x7fff001fedec = t737;
    *(uint8_t*)0x7fff001fedeb = t738;
    *(uint8_t*)0x7fff001fedea = t739;
    *(uint8_t*)0x7fff001fede9 = t740;
    *(uint64_t*)0x7fff001fede8 = v8973;

    // 0x140646e0e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t741;
    *(uint8_t*)0x7fff001fee0e = t742;
    *(uint8_t*)0x7fff001fee0d = t743;
    *(uint8_t*)0x7fff001fee0c = t744;
    *(uint8_t*)0x7fff001fee0b = t745;
    *(uint8_t*)0x7fff001fee0a = t746;
    *(uint8_t*)0x7fff001fee09 = t747;
    *(uint64_t*)0x7fff001fee08 = v9099;

    // 0x140646e1e: mov ecx, eax
    *(bytes<0>*)<sym> = t748;

    // 0x140646e20: shr ecx, 5
    *(bytes<0>*)<sym> = t749;

    // 0x140646e23: mov ebx, esi
    *(bytes<0>*)<sym> = t750;

    // 0x140646e2b: cmp dil, byte ptr [rbp - 2]
    *(bytes<0>*)<sym> = t751;

    // 0x140646e39: cmp dil, cl
    *(bytes<0>*)<sym> = t752;

    // 0x140646e53: movzx r11d, cl
    *(bytes<0>*)<sym> = t753;
    *(bytes<0>*)<sym> = t754;

    // 0x140646ed8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t755;
    *(uint8_t*)0x7fff001fedce = t756;
    *(uint8_t*)0x7fff001fedcd = t757;
    *(uint8_t*)0x7fff001fedcc = t758;
    *(uint8_t*)0x7fff001fedcb = t759;
    *(uint8_t*)0x7fff001fedca = t760;
    *(uint8_t*)0x7fff001fedc9 = t761;
    *(uint64_t*)0x7fff001fedc8 = v9368;

    // 0x140646ef5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t762;
    *(uint8_t*)0x7fff001fede6 = t763;
    *(uint8_t*)0x7fff001fede5 = t764;
    *(uint8_t*)0x7fff001fede4 = t765;
    *(uint8_t*)0x7fff001fede3 = t766;
    *(uint8_t*)0x7fff001fede2 = t767;
    *(uint8_t*)0x7fff001fede1 = t768;
    *(uint64_t*)0x7fff001fede0 = v9401;

    // 0x140646efd: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t769;
    *(uint8_t*)0x7fff001fedc6 = t770;
    *(uint8_t*)0x7fff001fedc5 = t771;
    *(uint8_t*)0x7fff001fedc4 = t772;
    *(uint8_t*)0x7fff001fedc3 = t773;
    *(uint8_t*)0x7fff001fedc2 = t774;
    *(uint8_t*)0x7fff001fedc1 = t775;
    *(uint64_t*)0x7fff001fedc0 = v9416;

    // 0x140646f1c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9463;

    // 0x140646f49: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t776;
    *(uint8_t*)0x7fff001fedde = t777;
    *(uint8_t*)0x7fff001feddd = t778;
    *(uint8_t*)0x7fff001feddc = t779;
    *(uint8_t*)0x7fff001feddb = t780;
    *(uint8_t*)0x7fff001fedda = t781;
    *(uint8_t*)0x7fff001fedd9 = t782;
    *(uint64_t*)0x7fff001fedd8 = v9516;

    // 0x140646f7d: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140646fab: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140646fb6: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140647009: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140647018: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t783;
    *(uint8_t*)0x7fff001fee46 = t784;
    *(uint8_t*)0x7fff001fee45 = t785;
    *(uint8_t*)0x7fff001fee44 = t786;
    *(uint8_t*)0x7fff001fee43 = t787;
    *(uint8_t*)0x7fff001fee42 = t788;
    *(uint8_t*)0x7fff001fee41 = t789;
    *(uint64_t*)0x7fff001fee40 = v9850;

    // 0x140647023: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t790;
    *(uint8_t*)0x7fff001fee4e = t791;
    *(uint8_t*)0x7fff001fee4d = t792;
    *(uint8_t*)0x7fff001fee4c = t793;
    *(uint8_t*)0x7fff001fee4b = t794;
    *(uint8_t*)0x7fff001fee4a = t795;
    *(uint8_t*)0x7fff001fee49 = t796;
    *(uint64_t*)0x7fff001fee48 = v9863;

    // 0x14064702f: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t797;
    *(uint8_t*)0x7fff001fee76 = t798;
    *(uint8_t*)0x7fff001fee75 = t799;
    *(uint8_t*)0x7fff001fee74 = t800;
    *(uint8_t*)0x7fff001fee73 = t801;
    *(uint8_t*)0x7fff001fee72 = t802;
    *(uint8_t*)0x7fff001fee71 = t803;
    *(uint64_t*)0x7fff001fee70 = v9876;

    // 0x14064703b: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t804;
    *(uint8_t*)0x7fff001feece = t805;
    *(uint8_t*)0x7fff001feecd = t806;
    *(uint8_t*)0x7fff001feecc = t807;
    *(uint8_t*)0x7fff001feecb = t808;
    *(uint8_t*)0x7fff001feeca = t809;
    *(uint8_t*)0x7fff001feec9 = t810;
    *(uint64_t*)0x7fff001feec8 = v9889;

    // 0x140647047: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t811;
    *(uint8_t*)0x7fff001fef2e = t812;
    *(uint8_t*)0x7fff001fef2d = t813;
    *(uint8_t*)0x7fff001fef2c = t814;
    *(uint8_t*)0x7fff001fef2b = t815;
    *(uint8_t*)0x7fff001fef2a = t816;
    *(uint8_t*)0x7fff001fef29 = t817;
    *(uint64_t*)0x7fff001fef28 = v9902;

    // 0x14064704f: mov qword ptr [r12 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v9075;

    // 0x14064705b: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t818;
    *(uint8_t*)0x7fff001fef6e = t819;
    *(uint8_t*)0x7fff001fef6d = t820;
    *(uint8_t*)0x7fff001fef6c = t821;
    *(uint8_t*)0x7fff001fef6b = t822;
    *(uint8_t*)0x7fff001fef6a = t823;
    *(uint8_t*)0x7fff001fef69 = t824;
    *(uint64_t*)0x7fff001fef68 = v9926;

    // 0x14064706a: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t825;
    *(uint8_t*)0x7fff001fef96 = t826;
    *(uint8_t*)0x7fff001fef95 = t827;
    *(uint8_t*)0x7fff001fef94 = t828;
    *(uint8_t*)0x7fff001fef93 = t829;
    *(uint8_t*)0x7fff001fef92 = t830;
    *(uint8_t*)0x7fff001fef91 = t831;
    *(uint64_t*)0x7fff001fef90 = v9941;

    // 0x140647078: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406470cc: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t832;
    *(uint8_t*)0x7fff001fefb6 = t833;
    *(uint8_t*)0x7fff001fefb5 = t834;
    *(uint8_t*)0x7fff001fefb4 = t835;
    *(uint8_t*)0x7fff001fefb3 = t836;
    *(uint8_t*)0x7fff001fefb2 = t837;
    *(uint8_t*)0x7fff001fefb1 = t838;
    *(uint64_t*)0x7fff001fefb0 = v10096;

    // 0x140647166: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t839;
    *(uint8_t*)0x7fff001fefde = t840;
    *(uint8_t*)0x7fff001fefdd = t841;
    *(uint8_t*)0x7fff001fefdb = t842;
    *(uint8_t*)0x7fff001fefda = t843;
    *(uint8_t*)0x7fff001fefd9 = t844;
    *(uint64_t*)0x7fff001fefd8 = v10252;

    // 0x14064720d: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v10408;

    // 0x140647264: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t845;
    *(uint8_t*)0x7fff001fefee = t846;
    *(uint8_t*)0x7fff001fefed = t847;
    *(uint8_t*)0x7fff001fefeb = t848;
    *(uint8_t*)0x7fff001fefea = t849;
    *(uint8_t*)0x7fff001fefe9 = t850;
    *(uint64_t*)0x7fff001fefe8 = v10505;

    // 0x140647280: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v10534;

    // 0x140488bb3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x140488bb7;

    // 0x1400f59a7: push rbp
    *(uint8_t*)0x7fff001feff7 = t851;
    *(uint8_t*)0x7fff001feff6 = t852;
    *(uint8_t*)0x7fff001feff5 = t853;
    *(uint8_t*)0x7fff001feff4 = t854;
    *(uint8_t*)0x7fff001feff3 = t855;
    *(uint8_t*)0x7fff001feff2 = t856;
    *(uint8_t*)0x7fff001feff1 = t857;
    *(uint64_t*)0x7fff001feff0 = v10787;

    // 0x1400f59a8: push r15
    *(uint8_t*)0x7fff001fefef = t858;
    *(uint8_t*)0x7fff001fefee = t859;
    *(uint8_t*)0x7fff001fefed = t860;
    *(uint8_t*)0x7fff001fefeb = t861;
    *(uint8_t*)0x7fff001fefea = t862;
    *(uint8_t*)0x7fff001fefe9 = t863;
    *(uint64_t*)0x7fff001fefe8 = v10781;

    // 0x1400f59aa: push r14
    *(uint8_t*)0x7fff001fefe7 = t864;
    *(uint8_t*)0x7fff001fefe6 = t865;
    *(uint8_t*)0x7fff001fefe5 = t866;
    *(uint8_t*)0x7fff001fefe3 = t867;
    *(uint8_t*)0x7fff001fefe2 = t868;
    *(uint8_t*)0x7fff001fefe1 = t869;
    *(uint64_t*)0x7fff001fefe0 = v10757;

    // 0x1400f59ac: push r13
    *(uint8_t*)0x7fff001fefdf = t870;
    *(uint8_t*)0x7fff001fefde = t871;
    *(uint8_t*)0x7fff001fefdd = t872;
    *(uint8_t*)0x7fff001fefdb = t873;
    *(uint8_t*)0x7fff001fefda = t874;
    *(uint8_t*)0x7fff001fefd9 = t875;
    *(uint64_t*)0x7fff001fefd8 = v10779;

    // 0x1400f59ae: push r12
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x60;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x4;
    *(uint64_t*)0x7fff001fefd0 = v10755;

    // 0x1400f59b0: push rsi
    *(uint8_t*)0x7fff001fefcf = t876;
    *(uint8_t*)0x7fff001fefce = t877;
    *(uint8_t*)0x7fff001fefcd = t878;
    *(uint8_t*)0x7fff001fefcc = t879;
    *(uint8_t*)0x7fff001fefcb = t880;
    *(uint8_t*)0x7fff001fefca = t881;
    *(uint8_t*)0x7fff001fefc9 = t882;
    *(uint64_t*)0x7fff001fefc8 = v10765;

    // 0x1400f59b1: push rdi
    *(uint8_t*)0x7fff001fefc7 = t883;
    *(uint8_t*)0x7fff001fefc6 = t884;
    *(uint8_t*)0x7fff001fefc5 = t885;
    *(uint8_t*)0x7fff001fefc4 = t886;
    *(uint8_t*)0x7fff001fefc3 = t887;
    *(uint8_t*)0x7fff001fefc2 = t888;
    *(uint8_t*)0x7fff001fefc1 = t889;
    *(uint64_t*)0x7fff001fefc0 = v10797;

    // 0x1400f59b2: push rbx
    *(uint8_t*)0x7fff001fefbf = t890;
    *(uint8_t*)0x7fff001fefbe = t891;
    *(uint8_t*)0x7fff001fefbd = t892;
    *(uint8_t*)0x7fff001fefbc = t893;
    *(uint8_t*)0x7fff001fefbb = t894;
    *(uint8_t*)0x7fff001fefba = t895;
    *(uint8_t*)0x7fff001fefb9 = t896;
    *(uint64_t*)0x7fff001fefb8 = v10795;

    // 0x1400f59c5: mov dword ptr [rbp + 0x174], r8d
    *(uint8_t*)0x7fff001fef17 = t897;
    *(uint8_t*)0x7fff001fef16 = t898;
    *(uint8_t*)0x7fff001fef15 = t899;
    *(uint8_t*)0x7fff001fef14 = t900;
    *(uint32_t*)0x7fff001fef14 = t901;

    // 0x1400f59cc: mov qword ptr [rbp + 0x1d0], rdx
    *(uint8_t*)0x7fff001fef77 = t902;
    *(uint8_t*)0x7fff001fef76 = t903;
    *(uint8_t*)0x7fff001fef75 = t904;
    *(uint8_t*)0x7fff001fef74 = t905;
    *(uint8_t*)0x7fff001fef73 = t906;
    *(uint8_t*)0x7fff001fef72 = t907;
    *(uint8_t*)0x7fff001fef71 = t908;
    *(uint64_t*)0x7fff001fef70 = v10801;

    // 0x1400f59d3: mov dword ptr [rbp + 0x170], ecx
    *(uint8_t*)0x7fff001fef13 = t909;
    *(uint8_t*)0x7fff001fef12 = t910;
    *(uint8_t*)0x7fff001fef11 = t911;
    *(uint8_t*)0x7fff001fef10 = t912;
    *(uint32_t*)0x7fff001fef10 = t913;

    // 0x1400f5a25: mov qword ptr [rbp + 0x178], rdx
    *(uint8_t*)0x7fff001fef1f = 0x97;
    *(uint8_t*)0x7fff001fef1e = 0x34;
    *(uint8_t*)0x7fff001fef1d = 0xda;
    *(uint8_t*)0x7fff001fef1c = 0x64;
    *(uint8_t*)0x7fff001fef1b = 0xce;
    *(uint8_t*)0x7fff001fef1a = 0x29;
    *(uint8_t*)0x7fff001fef19 = 0xe5;
    *(uint64_t*)0x7fff001fef18 = v11018;

    // 0x1400f5a44: mov qword ptr [rbp + 0x180], rdx
    *(uint8_t*)0x7fff001fef27 = 0x23;
    *(uint8_t*)0x7fff001fef26 = 0xc2;
    *(uint8_t*)0x7fff001fef25 = 0xe7;
    *(uint8_t*)0x7fff001fef24 = 0x35;
    *(uint8_t*)0x7fff001fef23 = 0xbd;
    *(uint8_t*)0x7fff001fef22 = 0x8e;
    *(uint8_t*)0x7fff001fef21 = 0xe1;
    *(uint64_t*)0x7fff001fef20 = v11045;

    // 0x1400f5a63: mov qword ptr [rbp + 0x58], rdx
    *(uint8_t*)0x7fff001fedff = 0x94;
    *(uint8_t*)0x7fff001fedfe = 0xf3;
    *(uint8_t*)0x7fff001fedfd = 0x5e;
    *(uint8_t*)0x7fff001fedfc = 0xa5;
    *(uint8_t*)0x7fff001fedfb = 0xee;
    *(uint8_t*)0x7fff001fedfa = 0x46;
    *(uint8_t*)0x7fff001fedf9 = 0xc;
    *(uint64_t*)0x7fff001fedf8 = v11072;

    // 0x1400f5a7f: mov qword ptr [rbp + 0x60], rdx
    *(uint8_t*)0x7fff001fee07 = 0x42;
    *(uint8_t*)0x7fff001fee06 = 0x22;
    *(uint8_t*)0x7fff001fee05 = 0x4c;
    *(uint8_t*)0x7fff001fee04 = 0xa;
    *(uint8_t*)0x7fff001fee03 = 0x5b;
    *(uint8_t*)0x7fff001fee02 = 0xcc;
    *(uint8_t*)0x7fff001fee01 = 0xb9;
    *(uint64_t*)0x7fff001fee00 = v11099;

    // 0x1400f5a9b: mov qword ptr [rbp + 0x68], rdx
    *(uint8_t*)0x7fff001fee0f = 0xa1;
    *(uint8_t*)0x7fff001fee0e = 0x9c;
    *(uint8_t*)0x7fff001fee0d = 0x86;
    *(uint8_t*)0x7fff001fee0c = 0x29;
    *(uint8_t*)0x7fff001fee0b = 0x11;
    *(uint8_t*)0x7fff001fee0a = 0x2;
    *(uint8_t*)0x7fff001fee09 = 0xed;
    *(uint64_t*)0x7fff001fee08 = v11126;

    // 0x1400f5ab7: mov qword ptr [rbp + 0x70], rdx
    *(uint8_t*)0x7fff001fee17 = 0xb8;
    *(uint8_t*)0x7fff001fee16 = 0xa2;
    *(uint8_t*)0x7fff001fee15 = 0x45;
    *(uint8_t*)0x7fff001fee14 = 0xed;
    *(uint8_t*)0x7fff001fee13 = 0xb8;
    *(uint8_t*)0x7fff001fee12 = 0x2;
    *(uint8_t*)0x7fff001fee11 = 0x88;
    *(uint64_t*)0x7fff001fee10 = v11153;

    // 0x1400f5ad3: mov qword ptr [rbp + 0x140], rdx
    *(uint8_t*)0x7fff001feee7 = 0x95;
    *(uint8_t*)0x7fff001feee6 = 0xf7;
    *(uint8_t*)0x7fff001feee5 = 0xf1;
    *(uint8_t*)0x7fff001feee4 = 0xfd;
    *(uint8_t*)0x7fff001feee3 = 0x82;
    *(uint8_t*)0x7fff001feee2 = 0x6d;
    *(uint8_t*)0x7fff001feee1 = 0xfb;
    *(uint64_t*)0x7fff001feee0 = v11180;

    // 0x1400f5af2: mov qword ptr [rbp + 0x78], rdx
    *(uint8_t*)0x7fff001fee1f = 0xe1;
    *(uint8_t*)0x7fff001fee1e = 0xe1;
    *(uint8_t*)0x7fff001fee1d = 0xba;
    *(uint8_t*)0x7fff001fee1c = 0x71;
    *(uint8_t*)0x7fff001fee1b = 0xb;
    *(uint8_t*)0x7fff001fee1a = 0x81;
    *(uint8_t*)0x7fff001fee19 = 0x6d;
    *(uint64_t*)0x7fff001fee18 = v11207;

    // 0x1400f5b0e: mov qword ptr [rbp + 0x148], rdx
    *(uint8_t*)0x7fff001feeef = 0xc3;
    *(uint8_t*)0x7fff001feeee = 0x3;
    *(uint8_t*)0x7fff001feeed = 0x86;
    *(uint8_t*)0x7fff001feeec = 0x6f;
    *(uint8_t*)0x7fff001feeeb = 0x36;
    *(uint8_t*)0x7fff001feeea = 0xa2;
    *(uint8_t*)0x7fff001feee9 = 0xa3;
    *(uint64_t*)0x7fff001feee8 = v11234;

    // 0x1400f5b2d: mov qword ptr [rbp + 0x80], rdx
    *(uint8_t*)0x7fff001fee27 = 0x28;
    *(uint8_t*)0x7fff001fee26 = 0x6f;
    *(uint8_t*)0x7fff001fee25 = 0x71;
    *(uint8_t*)0x7fff001fee24 = 0x31;
    *(uint8_t*)0x7fff001fee23 = 0x8c;
    *(uint8_t*)0x7fff001fee22 = 0xdb;
    *(uint8_t*)0x7fff001fee21 = 0xc9;
    *(uint64_t*)0x7fff001fee20 = v11261;

    // 0x1400f5b4c: mov qword ptr [rbp + 0x88], rdx
    *(uint8_t*)0x7fff001fee2f = 0x8a;
    *(uint8_t*)0x7fff001fee2e = 0xfb;
    *(uint8_t*)0x7fff001fee2d = 0xf0;
    *(uint8_t*)0x7fff001fee2c = 0xbe;
    *(uint8_t*)0x7fff001fee2b = 0x83;
    *(uint8_t*)0x7fff001fee2a = 0xf2;
    *(uint8_t*)0x7fff001fee29 = 0xfe;
    *(uint64_t*)0x7fff001fee28 = v11288;

    // 0x1400f5b6b: mov qword ptr [rbp + 0x188], rdx
    *(uint8_t*)0x7fff001fef2f = 0xfa;
    *(uint8_t*)0x7fff001fef2e = 0xd9;
    *(uint8_t*)0x7fff001fef2d = 0xf;
    *(uint8_t*)0x7fff001fef2c = 0x60;
    *(uint8_t*)0x7fff001fef2b = 0xfe;
    *(uint8_t*)0x7fff001fef2a = 0x8;
    *(uint8_t*)0x7fff001fef29 = 0x68;
    *(uint64_t*)0x7fff001fef28 = v11315;

    // 0x1400f5b8a: mov qword ptr [rbp + 0x90], rdx
    *(uint8_t*)0x7fff001fee37 = 0x17;
    *(uint8_t*)0x7fff001fee36 = 0x9f;
    *(uint8_t*)0x7fff001fee35 = 0x69;
    *(uint8_t*)0x7fff001fee34 = 0x1b;
    *(uint8_t*)0x7fff001fee33 = 0xe8;
    *(uint8_t*)0x7fff001fee32 = 0x5f;
    *(uint8_t*)0x7fff001fee31 = 0x25;
    *(uint64_t*)0x7fff001fee30 = v11342;

    // 0x1400f5ba9: mov qword ptr [rbp + 0x190], rdx
    *(uint8_t*)0x7fff001fef37 = 0xfd;
    *(uint8_t*)0x7fff001fef36 = 0x39;
    *(uint8_t*)0x7fff001fef35 = 0xf6;
    *(uint8_t*)0x7fff001fef34 = 0x22;
    *(uint8_t*)0x7fff001fef33 = 0xce;
    *(uint8_t*)0x7fff001fef32 = 0x9e;
    *(uint8_t*)0x7fff001fef31 = 0xf2;
    *(uint64_t*)0x7fff001fef30 = v11369;

    // 0x1400f5bcb: mov qword ptr [rbp + 0x128], rdx
    *(uint8_t*)0x7fff001feecf = 0x91;
    *(uint8_t*)0x7fff001feece = 0x88;
    *(uint8_t*)0x7fff001feecd = 0x29;
    *(uint8_t*)0x7fff001feecc = 0xa0;
    *(uint8_t*)0x7fff001feecb = 0x60;
    *(uint8_t*)0x7fff001feeca = 0xdf;
    *(uint8_t*)0x7fff001feec9 = 0x73;
    *(uint64_t*)0x7fff001feec8 = v11396;

    // 0x1400f5bed: mov qword ptr [rbp + 0x1b0], rdx
    *(uint8_t*)0x7fff001fef57 = 0x10;
    *(uint8_t*)0x7fff001fef56 = 0x7a;
    *(uint8_t*)0x7fff001fef55 = 0x6e;
    *(uint8_t*)0x7fff001fef54 = 0x59;
    *(uint8_t*)0x7fff001fef53 = 0x10;
    *(uint8_t*)0x7fff001fef52 = 0xb4;
    *(uint8_t*)0x7fff001fef51 = 0x61;
    *(uint64_t*)0x7fff001fef50 = v11422;

    // 0x1400f5c0f: mov qword ptr [rbp + 0x120], rdx
    *(uint8_t*)0x7fff001feec7 = 0x99;
    *(uint8_t*)0x7fff001feec6 = 0xde;
    *(uint8_t*)0x7fff001feec5 = 0x55;
    *(uint8_t*)0x7fff001feec4 = 0xee;
    *(uint8_t*)0x7fff001feec3 = 0x18;
    *(uint8_t*)0x7fff001feec2 = 0xa7;
    *(uint8_t*)0x7fff001feec1 = 0xf3;
    *(uint64_t*)0x7fff001feec0 = v11448;

    // 0x1400f5c31: mov qword ptr [rbp + 0x118], rdx
    *(uint8_t*)0x7fff001feebf = 0xbe;
    *(uint8_t*)0x7fff001feebe = 0x60;
    *(uint8_t*)0x7fff001feebd = 0xc1;
    *(uint8_t*)0x7fff001feebc = 0x27;
    *(uint8_t*)0x7fff001feebb = 0xa8;
    *(uint8_t*)0x7fff001feeba = 0x1a;
    *(uint8_t*)0x7fff001feeb9 = 0xed;
    *(uint64_t*)0x7fff001feeb8 = v11474;

    // 0x1400f5c44: mov dword ptr [rbp + 0x16c], ecx
    *(uint8_t*)0x7fff001fef0f = 0x7d;
    *(uint8_t*)0x7fff001fef0e = 0xc9;
    *(uint8_t*)0x7fff001fef0d = 0x71;
    *(uint8_t*)0x7fff001fef0c = 0x5d;
    *(uint32_t*)0x7fff001fef0c = 0x7dc9715d;

    // 0x1400f5c56: mov dword ptr [rbp + 0x168], ecx
    *(uint8_t*)0x7fff001fef0b = 0x24;
    *(uint8_t*)0x7fff001fef0a = 0xa8;
    *(uint8_t*)0x7fff001fef09 = 0x92;
    *(uint32_t*)0x7fff001fef08 = 0x24a89241;

    // 0x1400f5c68: mov word ptr [rbp + 0x202], cx
    *(uint8_t*)0x7fff001fefa3 = 0x31;
    *(uint8_t*)0x7fff001fefa2 = 0x7c;
    *(uint16_t*)0x7fff001fefa2 = 0x317c;

    // 0x1400f5c79: mov byte ptr [rbp + 0x216], cl
    *(uint8_t*)0x7fff001fefb6 = 0xb1;

    // 0x1400f5d0e: mov byte ptr [rbp + 0x217], r13b
    *(uint8_t*)0x7fff001fefb7 = 0xe1;

    // 0x1400f5d29: mov word ptr [rbp + 0x212], di
    *(uint8_t*)0x7fff001fefb3 = 0xa4;
    *(uint8_t*)0x7fff001fefb2 = 0x8;
    *(uint16_t*)0x7fff001fefb2 = 0xa408;

    // 0x1400f5d4b: mov qword ptr [rbp + 0x110], rsi
    *(uint8_t*)0x7fff001feeb7 = 0x36;
    *(uint8_t*)0x7fff001feeb6 = 0x1e;
    *(uint8_t*)0x7fff001feeb5 = 0x17;
    *(uint8_t*)0x7fff001feeb4 = 0x5b;
    *(uint8_t*)0x7fff001feeb3 = 0x48;
    *(uint8_t*)0x7fff001feeb2 = 0xac;
    *(uint8_t*)0x7fff001feeb1 = 0xdc;
    *(uint64_t*)0x7fff001feeb0 = v11670;

    // 0x1400f5d6d: mov qword ptr [rbp + 0x160], rsi
    *(uint8_t*)0x7fff001fef07 = 0x33;
    *(uint8_t*)0x7fff001fef06 = 0xf5;
    *(uint8_t*)0x7fff001fef05 = 0x2d;
    *(uint8_t*)0x7fff001fef04 = 0xec;
    *(uint8_t*)0x7fff001fef03 = 0x64;
    *(uint8_t*)0x7fff001fef02 = 0x3d;
    *(uint8_t*)0x7fff001fef01 = 0x25;
    *(uint64_t*)0x7fff001fef00 = v11696;

    // 0x1400f5d88: mov qword ptr [rbp + 0x108], rsi
    *(uint8_t*)0x7fff001feeaf = 0x71;
    *(uint8_t*)0x7fff001feeae = 0x2c;
    *(uint8_t*)0x7fff001feead = 0xe0;
    *(uint8_t*)0x7fff001feeac = 0xe4;
    *(uint8_t*)0x7fff001feeab = 0x19;
    *(uint8_t*)0x7fff001feeaa = 0xb8;
    *(uint8_t*)0x7fff001feea9 = 0xdf;
    *(uint64_t*)0x7fff001feea8 = v11722;

    // 0x1400f5da2: mov qword ptr [rbp + 0x100], rsi
    *(uint8_t*)0x7fff001feea7 = 0xe9;
    *(uint8_t*)0x7fff001feea6 = 0x2c;
    *(uint8_t*)0x7fff001feea5 = 0x7b;
    *(uint8_t*)0x7fff001feea4 = 0xda;
    *(uint8_t*)0x7fff001feea3 = 0x3d;
    *(uint8_t*)0x7fff001feea2 = 0xe5;
    *(uint8_t*)0x7fff001feea1 = 0xff;
    *(uint64_t*)0x7fff001feea0 = v11746;

    // 0x1400f5db9: mov qword ptr [rbp + 0xf8], rsi
    *(uint8_t*)0x7fff001fee9f = 0xd1;
    *(uint8_t*)0x7fff001fee9e = 0xa0;
    *(uint8_t*)0x7fff001fee9d = 0x2c;
    *(uint8_t*)0x7fff001fee9c = 0x53;
    *(uint8_t*)0x7fff001fee9b = 0x6c;
    *(uint8_t*)0x7fff001fee9a = 0x18;
    *(uint8_t*)0x7fff001fee99 = 0x4c;
    *(uint64_t*)0x7fff001fee98 = v11770;

    // 0x1400f5ddb: mov qword ptr [rbp + 0xf0], rsi
    *(uint8_t*)0x7fff001fee97 = 0x3;
    *(uint8_t*)0x7fff001fee96 = 0xdb;
    *(uint8_t*)0x7fff001fee95 = 0x9d;
    *(uint8_t*)0x7fff001fee94 = 0xa7;
    *(uint8_t*)0x7fff001fee93 = 0x5b;
    *(uint8_t*)0x7fff001fee92 = 0xc7;
    *(uint8_t*)0x7fff001fee91 = 0xc3;
    *(uint64_t*)0x7fff001fee90 = v11794;

    // 0x1400f5dfd: mov qword ptr [rbp + 0x1a8], rsi
    *(uint8_t*)0x7fff001fef4f = 0x7c;
    *(uint8_t*)0x7fff001fef4e = 0x2f;
    *(uint8_t*)0x7fff001fef4d = 0xdc;
    *(uint8_t*)0x7fff001fef4c = 0xc3;
    *(uint8_t*)0x7fff001fef4b = 0xbd;
    *(uint8_t*)0x7fff001fef4a = 0x49;
    *(uint8_t*)0x7fff001fef49 = 0x55;
    *(uint64_t*)0x7fff001fef48 = v11820;

    // 0x1400f5e1f: mov qword ptr [rbp + 0x1a0], rsi
    *(uint8_t*)0x7fff001fef47 = 0xbf;
    *(uint8_t*)0x7fff001fef46 = 0x82;
    *(uint8_t*)0x7fff001fef45 = 0x6;
    *(uint8_t*)0x7fff001fef44 = 0x12;
    *(uint8_t*)0x7fff001fef43 = 0xec;
    *(uint8_t*)0x7fff001fef42 = 0xed;
    *(uint8_t*)0x7fff001fef41 = 0x2e;
    *(uint64_t*)0x7fff001fef40 = v11846;

    // 0x1400f5e3a: mov qword ptr [rbp + 0x198], rsi
    *(uint8_t*)0x7fff001fef3f = 0x5a;
    *(uint8_t*)0x7fff001fef3e = 0x1;
    *(uint8_t*)0x7fff001fef3d = 0x27;
    *(uint8_t*)0x7fff001fef3c = 0xa7;
    *(uint8_t*)0x7fff001fef3b = 0x19;
    *(uint8_t*)0x7fff001fef3a = 0x96;
    *(uint8_t*)0x7fff001fef39 = 0x1b;
    *(uint64_t*)0x7fff001fef38 = v11872;

    // 0x1400f5e5c: mov qword ptr [rbp + 0xe8], rsi
    *(uint8_t*)0x7fff001fee8f = 0x79;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x71;
    *(uint8_t*)0x7fff001fee8c = 0x8a;
    *(uint8_t*)0x7fff001fee8b = 0x6f;
    *(uint8_t*)0x7fff001fee8a = 0xf0;
    *(uint8_t*)0x7fff001fee89 = 0x3e;
    *(uint64_t*)0x7fff001fee88 = v11896;

    // 0x1400f5e76: mov qword ptr [rbp + 0xe0], rsi
    *(uint8_t*)0x7fff001fee87 = 0x9b;
    *(uint8_t*)0x7fff001fee86 = 0xc;
    *(uint8_t*)0x7fff001fee85 = 0x95;
    *(uint8_t*)0x7fff001fee84 = 0xa7;
    *(uint8_t*)0x7fff001fee83 = 0xa0;
    *(uint8_t*)0x7fff001fee82 = 0xaf;
    *(uint8_t*)0x7fff001fee81 = 0x98;
    *(uint64_t*)0x7fff001fee80 = v11922;

    // 0x1400f5e98: mov qword ptr [rbp + 0xd8], rsi
    *(uint8_t*)0x7fff001fee7f = 0x46;
    *(uint8_t*)0x7fff001fee7e = 0x3d;
    *(uint8_t*)0x7fff001fee7d = 0x3c;
    *(uint8_t*)0x7fff001fee7c = 0x7;
    *(uint8_t*)0x7fff001fee7b = 0xbe;
    *(uint8_t*)0x7fff001fee7a = 0xc1;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = v11946;

    // 0x1400f5eb4: mov word ptr [rbp + 0x200], r12w
    *(uint8_t*)0x7fff001fefa1 = 0x44;
    *(uint16_t*)0x7fff001fefa0 = 0x44d6;

    // 0x1400f5ed0: mov word ptr [rbp + 0x1fe], dx
    *(uint8_t*)0x7fff001fef9f = 0x42;
    *(uint8_t*)0x7fff001fef9e = 0xfb;
    *(uint16_t*)0x7fff001fef9e = 0x42fb;

    // 0x1400f5ee8: mov byte ptr [rbp + 0x215], cl
    *(uint8_t*)0x7fff001fefb5 = 0x2;

    // 0x1400f5f09: mov qword ptr [rbp + 0x158], rsi
    *(uint8_t*)0x7fff001feeff = 0x1a;
    *(uint8_t*)0x7fff001feefe = 0xd1;
    *(uint8_t*)0x7fff001feefd = 0x1a;
    *(uint8_t*)0x7fff001feefc = 0xa4;
    *(uint8_t*)0x7fff001feefb = 0xad;
    *(uint8_t*)0x7fff001feefa = 0x28;
    *(uint8_t*)0x7fff001feef9 = 0x8a;
    *(uint64_t*)0x7fff001feef8 = v12025;

    // 0x1400f5f31: mov qword ptr [rbp + 0xd0], rsi
    *(uint8_t*)0x7fff001fee77 = 0xf7;
    *(uint8_t*)0x7fff001fee76 = 0xa8;
    *(uint8_t*)0x7fff001fee75 = 0xb3;
    *(uint8_t*)0x7fff001fee74 = 0xe2;
    *(uint8_t*)0x7fff001fee73 = 0xb6;
    *(uint8_t*)0x7fff001fee72 = 0x37;
    *(uint8_t*)0x7fff001fee71 = 0x7b;
    *(uint64_t*)0x7fff001fee70 = v12051;

    // 0x1400f5f45: mov qword ptr [rbp + 0x150], r11
    *(uint8_t*)0x7fff001feef7 = 0xb4;
    *(uint8_t*)0x7fff001feef6 = 0x4f;
    *(uint8_t*)0x7fff001feef5 = 0xd2;
    *(uint8_t*)0x7fff001feef4 = 0xa5;
    *(uint8_t*)0x7fff001feef3 = 0x24;
    *(uint8_t*)0x7fff001feef2 = 0xd5;
    *(uint8_t*)0x7fff001feef1 = 0x3f;
    *(uint64_t*)0x7fff001feef0 = v12081;

    // 0x1400f5f53: mov dword ptr [rbp + 0x1e4], r9d
    *(uint8_t*)0x7fff001fef87 = 0xde;
    *(uint8_t*)0x7fff001fef86 = 0x92;
    *(uint8_t*)0x7fff001fef85 = 0x5;
    *(uint8_t*)0x7fff001fef84 = 0xae;
    *(uint32_t*)0x7fff001fef84 = 0xde9205ae;

    // 0x1400f5f67: mov qword ptr [rbp + 0xc8], r8
    *(uint8_t*)0x7fff001fee6f = 0xa4;
    *(uint8_t*)0x7fff001fee6e = 0x2d;
    *(uint8_t*)0x7fff001fee6d = 0x96;
    *(uint8_t*)0x7fff001fee6c = 0x9f;
    *(uint8_t*)0x7fff001fee6b = 0x35;
    *(uint8_t*)0x7fff001fee6a = 0xdb;
    *(uint8_t*)0x7fff001fee69 = 0x3e;
    *(uint64_t*)0x7fff001fee68 = v12115;

    // 0x1400f5f74: mov dword ptr [rbp + 0x204], edi
    *(uint8_t*)0x7fff001fefa7 = 0xdb;
    *(uint8_t*)0x7fff001fefa6 = 0x1b;
    *(uint8_t*)0x7fff001fefa5 = 0x2e;
    *(uint8_t*)0x7fff001fefa4 = 0x6f;
    *(uint32_t*)0x7fff001fefa4 = 0xdb1b2e6f;

    // 0x1400f5f87: mov qword ptr [rbp + 0xc0], r8
    *(uint8_t*)0x7fff001fee67 = 0x24;
    *(uint8_t*)0x7fff001fee66 = 0x98;
    *(uint8_t*)0x7fff001fee65 = 0x7c;
    *(uint8_t*)0x7fff001fee64 = 0xd1;
    *(uint8_t*)0x7fff001fee63 = 0xb8;
    *(uint8_t*)0x7fff001fee62 = 0xd8;
    *(uint8_t*)0x7fff001fee61 = 0x4d;
    *(uint64_t*)0x7fff001fee60 = v12149;

    // 0x1400f5f9b: mov qword ptr [rbp + 0xb8], r8
    *(uint8_t*)0x7fff001fee5f = 0x2a;
    *(uint8_t*)0x7fff001fee5e = 0xb1;
    *(uint8_t*)0x7fff001fee5d = 0x22;
    *(uint8_t*)0x7fff001fee5c = 0xf6;
    *(uint8_t*)0x7fff001fee5b = 0x75;
    *(uint8_t*)0x7fff001fee5a = 0x38;
    *(uint8_t*)0x7fff001fee59 = 0x4;
    *(uint64_t*)0x7fff001fee58 = v12169;

    // 0x1400f5fa7: mov word ptr [rbp + 0x1fc], ax
    *(uint8_t*)0x7fff001fef9d = 0x43;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint16_t*)0x7fff001fef9c = 0x4301;

    // 0x1400f5fd7: mov qword ptr [rbp + 0xb0], rax
    *(uint8_t*)0x7fff001fee57 = 0xce;
    *(uint8_t*)0x7fff001fee56 = 0x31;
    *(uint8_t*)0x7fff001fee55 = 0x9e;
    *(uint8_t*)0x7fff001fee54 = 0xf;
    *(uint8_t*)0x7fff001fee53 = 0xfa;
    *(uint8_t*)0x7fff001fee52 = 0xcf;
    *(uint8_t*)0x7fff001fee51 = 0x29;
    *(uint64_t*)0x7fff001fee50 = v12201;

    // 0x1400f5feb: mov qword ptr [rbp + 0xa8], rax
    *(uint8_t*)0x7fff001fee4f = 0x6;
    *(uint8_t*)0x7fff001fee4e = 0x29;
    *(uint8_t*)0x7fff001fee4d = 0x82;
    *(uint8_t*)0x7fff001fee4c = 0x1d;
    *(uint8_t*)0x7fff001fee4b = 0xf3;
    *(uint8_t*)0x7fff001fee4a = 0xdc;
    *(uint8_t*)0x7fff001fee49 = 0xe8;
    *(uint64_t*)0x7fff001fee48 = v12252;

    // 0x1400f5fff: mov qword ptr [rbp + 0xa0], rax
    *(uint8_t*)0x7fff001fee47 = 0x4b;
    *(uint8_t*)0x7fff001fee46 = 0xd9;
    *(uint8_t*)0x7fff001fee45 = 0x69;
    *(uint8_t*)0x7fff001fee44 = 0xf0;
    *(uint8_t*)0x7fff001fee43 = 0x7d;
    *(uint8_t*)0x7fff001fee42 = 0xd;
    *(uint8_t*)0x7fff001fee41 = 0x19;
    *(uint64_t*)0x7fff001fee40 = v12272;

    // 0x1400f6013: mov qword ptr [rbp + 0x98], rax
    *(uint8_t*)0x7fff001fee3f = 0xee;
    *(uint8_t*)0x7fff001fee3e = 0x38;
    *(uint8_t*)0x7fff001fee3d = 0x88;
    *(uint8_t*)0x7fff001fee3c = 0x7a;
    *(uint8_t*)0x7fff001fee3b = 0x43;
    *(uint8_t*)0x7fff001fee3a = 0x65;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = v12292;

    // 0x1400f601a: mov qword ptr [rbp + 0x1b8], rdi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x10;
    *(uint64_t*)0x7fff001fef58 = v12232;

    // 0x1400f6021: mov qword ptr [rbp + 0x1f0], r15
    *(uint8_t*)0x7fff001fef97 = t914;
    *(uint8_t*)0x7fff001fef96 = t915;
    *(uint8_t*)0x7fff001fef95 = t916;
    *(uint8_t*)0x7fff001fef94 = t917;
    *(uint8_t*)0x7fff001fef93 = t918;
    *(uint8_t*)0x7fff001fef92 = t919;
    *(uint8_t*)0x7fff001fef91 = t920;
    *(uint64_t*)0x7fff001fef90 = v12217;

    // 0x1400f602f: cmp rax, qword ptr [rbp + 0x128]
    *(bytes<0>*)<sym> = t921;

    // 0x1400f6059: call rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0xf;
    *(uint8_t*)0x7fff001fed19 = 0x60;
    *(uint64_t*)0x7fff001fed18 = 0x1400f605b;

    // 0xfd39f622ce9f0351: add byte ptr [rax], al
    *(uint8_t*)0xfd39f622ce9ef2e5 = 0x33;
```
