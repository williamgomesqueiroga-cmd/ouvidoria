create database if not exists minha_ouvidoria;

use minha_ouvidoria;

set names utf8mb4;

create table if not exists manifestacoes (
    codigo int not null auto_increment,
    tipo varchar(20) not null,
    autor varchar(100) not null default 'Anônimo',
    descricao text not null,
    status varchar(20) not null default 'Aberta',
    data_criacao datetime not null default current_timestamp,
    primary key (codigo)
);
