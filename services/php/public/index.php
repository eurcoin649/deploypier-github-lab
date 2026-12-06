<?php
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
$revision=1;
$path=parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
if ($path==='/health') { echo json_encode(['ok'=>true]); exit; }
if ($path!=='/') { http_response_code(404); echo json_encode(['ok'=>false]); exit; }
echo json_encode(['ok'=>true,'runtime'=>'github-lab-php','sapi'=>PHP_SAPI,'revision'=>$revision,'message'=>getenv('APP_MESSAGE')?:'GitHub V1']);
