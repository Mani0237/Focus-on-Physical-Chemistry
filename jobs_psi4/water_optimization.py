import psi4

# Set memory and output file
psi4.set_memory('500 MB')
psi4.core.set_output_file('output.dat', False)

# define molecular geometry
molecule = psi4.geometry("""
0 1 
O
H 1 0.96
H 1 0.96 2 104.5
""")

# set computation method and basis set
method = 'scf'
basis = 'sto-3g'

# perform a geometry optimization
psi4.optimize(f'{method}/{basis}') 

basis_sets = ['sto-3g', '6-31G', 'cc-pVDZ']

for basis in basis_sets:
    energy = psi4.energy(f'scf/{basis}')
    print(f"Energy with {basis}: {energy} Hartree")


dft_functionals = ['b3lyp', 'pbe', 'm06-2x']

for functional in dft_functionals:
    energy = psi4.energy(f'{functional}/6-31G*')
    print(f"Energy with {functional}: {energy} Hartree")
