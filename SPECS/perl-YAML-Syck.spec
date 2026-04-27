Name:           perl-YAML-Syck
Version:        1.36
Release:        1%{?dist}
Summary:        Fast, lightweight YAML loader and dumper
Summary(ru):    Быстрый YAML загрузчик/дампер на базе libsyck

# RU: gram.*: GPL-2.0-or-later; прочие файлы: MIT. В COPYING libsyck упоминается BSD, но по факту это MIT (как у апстрима).
# EN: gram.*: GPL-2.0-or-later; remaining files: MIT. COPYING mentions BSD, but upstream effectively uses MIT.
License:        GPL-2.0-or-later AND MIT
URL:            https://metacpan.org/release/YAML-Syck
Source0:        https://cpan.metacpan.org/modules/by-module/YAML/YAML-Syck-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: XS-модуль — архитектурно-зависимый пакет (BuildArch не задаём).
# EN: XS module — architecture-dependent package (do not set BuildArch).
%{?perl_default_filter}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Carp)
BuildRequires:  perl(Config)
BuildRequires:  perl(Data::Dumper)
BuildRequires:  perl(DynaLoader)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(FindBin)
BuildRequires:  perl(IO::File)
BuildRequires:  perl(Storable)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(Tie::Hash)
BuildRequires:  perl(XSLoader)
BuildRequires:  perl(constant)
BuildRequires:  perl(strict)
BuildRequires:  perl(vars)
BuildRequires:  perl(warnings)
BuildRequires:  perl(utf8)
BuildRequires:  perl-devel

%description
YAML::Syck provides a Perl interface to the libsyck serialization library. It
exports Dump and Load to convert Perl data structures to YAML strings and back.

%description -l ru
YAML::Syck — быстрый YAML парсер/дампер для Perl, использующий библиотеку
libsyck. Экспортирует функции Dump и Load для преобразования структур данных
Perl в YAML и обратно.

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%prep
%setup -q -n YAML-Syck-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    OPTIMIZE="%{optflags}" \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%{__rm} -rf %{buildroot}

%make_install

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license COPYING
%doc Changes COMPATIBILITY README.md

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 1.36-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
